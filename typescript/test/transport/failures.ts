// The checks of the package's fetch on Node (src/transport/) when its call does not go as it
// asked: a server that sends GOAWAY, refuses a stream, drops the connection or sends a body it
// cannot decode, a redirect, and the calls Node's fetch makes instead (a large body or a stream's,
// a server of HTTP/1.1 alone, plain HTTP, a fetch put in globalThis's place, a proxy).
import assert from "node:assert/strict";
import type * as http from "node:http";
import * as http2 from "node:http2";
import { check } from "../checks.ts";
import { against, answer, dualStandIn, eventually, failure, http1StandIn, plainStandIn, pooled, standIn } from "./harness.ts";

const encoder = new TextEncoder();

check("transport: after a GOAWAY the next call goes on a new connection", async () => {
  const handle = (stream: http2.ServerHttp2Stream, _headers: http2.IncomingHttpHeaders, session: http2.ServerHttp2Session) => {
    answer(stream);
    stream.once("close", () => session.goaway(http2.constants.NGHTTP2_NO_ERROR, stream.id ?? 0));
  };
  await against(standIn(handle), async (server) => {
    const { fetch, sessions } = pooled();
    await fetch(server.url);
    await eventually(() => sessions(server.url) === 0, "the session went away");
    await fetch(server.url);

    assert.equal(server.connections, 2);
  });
});

check("transport: a call above the last stream a GOAWAY says the server processed is made again on a new connection", async () => {
  let first: http2.ServerHttp2Stream | undefined;
  const handle = (stream: http2.ServerHttp2Stream, _headers: http2.IncomingHttpHeaders, session: http2.ServerHttp2Session) => {
    if (server.requests === 1) {
      first = stream;
    } else if (server.requests === 2) {
      session.goaway(http2.constants.NGHTTP2_NO_ERROR, first?.id ?? 0);
      if (first) answer(first, "processed");
    } else {
      answer(stream, "again");
    }
  };
  const server = await standIn(handle);
  await against(Promise.resolve(server), async () => {
    const { fetch } = pooled();
    const processed = fetch(server.url, { method: "POST", body: encoder.encode("first") });
    await eventually(() => server.requests === 1, "the first call came");
    const refused = fetch(server.url, { method: "POST", body: encoder.encode("second") });

    assert.equal(await (await processed).text(), "processed");
    assert.equal(await (await refused).text(), "again");
    assert.equal(server.connections, 2);
    assert.equal(server.requests, 3);
  });
});

check("transport: a call the server refused unprocessed (REFUSED_STREAM) is made again, and once only", async () => {
  const handle = (stream: http2.ServerHttp2Stream, headers: http2.IncomingHttpHeaders) => {
    if (headers[":path"] === "/always" || server.requests === 1) stream.close(http2.constants.NGHTTP2_REFUSED_STREAM);
    else answer(stream, "again");
  };
  const server = await standIn(handle);
  await against(Promise.resolve(server), async () => {
    const { fetch } = pooled();
    assert.equal(await (await fetch(server.url, { method: "POST", body: encoder.encode("once") })).text(), "again");
    assert.equal(server.requests, 2);

    const error = await failure(fetch(`${server.url}/always`, { method: "POST" }));
    assert.ok(error instanceof TypeError && error.message === "fetch failed", `failed with ${String(error)}`);
    assert.equal(server.requests, 4);
  });
});

check("transport: a connection that drops fails its calls, and the next call makes another", async () => {
  const handle = (stream: http2.ServerHttp2Stream) => {
    if (server.requests === 1) server.drop();
    else answer(stream, "back");
  };
  const server = await standIn(handle);
  await against(Promise.resolve(server), async () => {
    const { fetch } = pooled();
    const error = await failure(fetch(server.url, { method: "POST" }));
    assert.ok(error instanceof TypeError && error.message === "fetch failed", `failed with ${String(error)}`);
    assert.ok(error.cause !== undefined, "with no cause");

    assert.equal(await (await fetch(server.url)).text(), "back");
    assert.equal(server.connections, 2);
  });
});

check("transport: an answer whose compressed body is corrupt fails its reader, and resets its stream", async () => {
  let reset: number | undefined;
  const handle = (stream: http2.ServerHttp2Stream) => {
    stream.on("close", () => {
      reset = stream.rstCode;
    });
    stream.respond({ ":status": 200, "content-encoding": "gzip" });
    // And the stream stays open: only the client's reset ends it.
    stream.write("this is not gzip");
  };
  await against(standIn(handle), async (server) => {
    const { fetch, streams } = pooled();
    const error = await failure((await fetch(server.url)).arrayBuffer());

    assert.ok(error instanceof TypeError, String(error));
    await eventually(() => streams(server.url) === 0, "the stream was let go");
    await eventually(() => reset !== undefined, "the stream was reset");
    assert.equal(reset, http2.constants.NGHTTP2_CANCEL);
  });
});

check("transport: a body larger than 256 KiB, or given as a stream, goes by Node's fetch; one of 256 KiB over the session", async () => {
  const lengthOf = (body: AsyncIterable<Buffer>, respond: (length: number) => void) =>
    void (async () => {
      let length = 0;
      for await (const chunk of body) length += chunk.length;
      respond(length);
    })();
  const overHttp2 = (stream: http2.ServerHttp2Stream) =>
    lengthOf(stream, (length) => {
      stream.respond({ ":status": 200 });
      stream.end(`h2 ${length}`);
    });
  const overHttp1 = (request: http.IncomingMessage, response: http.ServerResponse) => lengthOf(request, (length) => response.end(`http/1.1 ${length}`));
  await against(dualStandIn(overHttp2, overHttp1), async (server) => {
    const { fetch } = pooled();
    const sent = async (init: RequestInit) => (await fetch(server.url, { method: "POST", ...init })).text();
    const parts = new ReadableStream<Uint8Array>({
      start(controller) {
        controller.enqueue(new Uint8Array(3));
        controller.enqueue(new Uint8Array(4));
        controller.close();
      },
    });

    assert.equal(await sent({ body: new Uint8Array(256 << 10) }), `h2 ${256 << 10}`);
    assert.equal(await sent({ body: new Uint8Array((256 << 10) + 1) }), `http/1.1 ${(256 << 10) + 1}`);
    assert.equal(await sent({ body: new Blob([new Uint8Array(1 << 20)]) }), `http/1.1 ${1 << 20}`);
    assert.equal(await sent({ body: parts, duplex: "half" } as RequestInit), "http/1.1 7");
    assert.equal(server.http1Requests, 3);
  });
});

check("transport: a redirect fails a call that allows none, and is the answer of one that follows none", async () => {
  const handle = (stream: http2.ServerHttp2Stream) => {
    stream.resume();
    stream.respond({ ":status": 302, location: "/elsewhere" }, { endStream: true });
  };
  await against(standIn(handle), async (server) => {
    const { fetch } = pooled();
    const error = await failure(fetch(server.url, { redirect: "error" }));
    assert.ok(error instanceof TypeError, `failed with ${String(error)}`);
    assert.equal((await fetch(server.url, { redirect: "manual" })).status, 302);
  });
});

check("transport: a server of HTTP/1.1 alone is called by Node's fetch, and its handshake is not offered HTTP/2 again", async () => {
  await against(
    http1StandIn((_request, response) => response.end("http/1.1")),
    async (server) => {
      const { fetch, sessions } = pooled();
      for (let call = 0; call < 3; call++) assert.equal(await (await fetch(server.url)).text(), "http/1.1");

      assert.equal(sessions(server.url), 0);
      // The handshake that offered HTTP/2, then Node's fetch's one connection, kept for every call.
      assert.equal(server.connections, 2);
      assert.equal(server.requests, 3);
    },
  );
});

check("transport: a URL of plain HTTP is called by Node's fetch", async () => {
  await against(
    plainStandIn((_request, response) => response.end("plain")),
    async (server) => {
      const { fetch, sessions } = pooled();
      assert.equal(await (await fetch(server.url)).text(), "plain");
      assert.equal(sessions(server.url), 0);
    },
  );
});

check("transport: a call while globalThis.fetch is not Node's own goes to it", async () => {
  await against(standIn((stream) => answer(stream)), async (server) => {
    const { fetch } = pooled();
    const global = globalThis as { fetch: typeof globalThis.fetch };
    const own = global.fetch;
    const called: string[] = [];
    global.fetch = async (input) => {
      called.push(String(input));
      return new Response("replaced");
    };
    try {
      assert.equal(await (await fetch(server.url)).text(), "replaced");
    } finally {
      global.fetch = own;
    }
    assert.deepStrictEqual(called, [server.url]);
    assert.equal(server.requests, 0);
  });
});

check("transport: a call while an environment variable names a proxy goes to Node's fetch", async () => {
  await against(
    http1StandIn((_request, response) => response.end("node's")),
    async (server) => {
      const { fetch, sessions } = pooled();
      process.env.HTTPS_PROXY = "http://proxy.invalid:3128";
      try {
        assert.equal(await (await fetch(server.url)).text(), "node's");
      } finally {
        delete process.env.HTTPS_PROXY;
      }
      // Node's fetch reads no proxy from the environment unless told to, and called the server
      // itself: the package's own offered it no handshake.
      assert.equal(server.connections, 1);
      assert.equal(sessions(server.url), 0);
    },
  );
});

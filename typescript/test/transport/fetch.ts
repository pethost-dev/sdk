// The checks of the package's fetch on Node (src/transport/): its calls over HTTP/2 against
// servers on this host, each check with a pool of its own, so that what it counts is its own.
// What it does when a server goes away, refuses a call or has no HTTP/2 is failures.ts's, the
// pool every client of the process shares clients.ts's, and a process's exit exit.ts's.
import assert from "node:assert/strict";
import * as http2 from "node:http2";
import { gzipSync } from "node:zlib";
import { exchange } from "../../dist/transport/exchange.js";
import { check } from "../checks.ts";
import { against, answer, eventually, failure, pooled, received, standIn } from "./harness.ts";

const encoder = new TextEncoder();
const decoder = new TextDecoder();

check("transport: a hundred calls at once make one connection, and share its session", async () => {
  await against(standIn((stream) => answer(stream, "ok")), async (server) => {
    const { fetch, sessions } = pooled();
    const answers = await Promise.all(Array.from({ length: 100 }, () => fetch(server.url, { method: "POST" })));

    assert.deepStrictEqual(new Set(await Promise.all(answers.map((answered) => answered.text()))), new Set(["ok"]));
    assert.equal(server.connections, 1);
    assert.equal(server.requests, 100);
    assert.equal(sessions(server.url), 1);
  });
});

check("transport: a server that takes two streams at once gets a second connection for the third and fourth call", async () => {
  const held: http2.ServerHttp2Stream[] = [];
  const handle = (stream: http2.ServerHttp2Stream) => {
    if (held.push(stream) === 1) return answer(stream);
    // The four calls at once wait until each has come, so each had a stream of its own at once.
    if (held.length === 5) for (const waiting of held.slice(1)) answer(waiting);
  };
  await against(standIn(handle, { settings: { maxConcurrentStreams: 2 } }), async (server) => {
    const { fetch, streams } = pooled();
    await (await fetch(server.url)).arrayBuffer();
    await eventually(() => streams(server.url) === 0, "the first call's stream closed");
    await Promise.all(Array.from({ length: 4 }, () => fetch(server.url)));

    assert.equal(server.connections, 2);
    assert.equal(server.requests, 5);
  });
});

check("transport: a hundred calls at once to a server that takes ten streams, its limit not yet known, all succeed", async () => {
  // Each answer waits a little, so the calls overlap whatever order they come in.
  const handle = (stream: http2.ServerHttp2Stream) => void setTimeout(() => answer(stream, "ok"), 20);
  await against(standIn(handle, { settings: { maxConcurrentStreams: 10 } }), async (server) => {
    const { fetch } = pooled();
    const answers = await Promise.allSettled(Array.from({ length: 100 }, () => fetch(server.url, { method: "POST" }).then((answered) => answered.text())));

    const failed = answers.filter((answered) => answered.status === "rejected");
    assert.deepStrictEqual(failed, [], `${failed.length} of 100 calls failed`);
    assert.deepStrictEqual(new Set(answers.map((answered) => answered.status === "fulfilled" && answered.value)), new Set(["ok"]));
  });
});

check("transport: an answer's body is read as it comes", async () => {
  let readFirst = () => {};
  const firstRead = new Promise<void>((resolve) => {
    readFirst = resolve;
  });
  const handle = (stream: http2.ServerHttp2Stream) => {
    stream.respond({ ":status": 200 });
    stream.write("first");
    void firstRead.then(() => stream.end("second"));
  };
  await against(standIn(handle), async (server) => {
    const { fetch } = pooled();
    const reader = (await fetch(server.url)).body!.getReader();

    const first = await reader.read();
    assert.equal(decoder.decode(first.value), "first", "the first chunk did not come before the body's end");
    readFirst();
    let rest = "";
    for (let read = await reader.read(); !read.done; read = await reader.read()) rest += decoder.decode(read.value);
    assert.equal(rest, "second");
  });
});

check("transport: a body the reader cancels resets its stream, and the connection takes the next call", async () => {
  let reset: number | undefined;
  const handle = (stream: http2.ServerHttp2Stream, headers: http2.IncomingHttpHeaders) => {
    if (headers[":path"] === "/next") return answer(stream, "next");
    stream.on("close", () => {
      reset = stream.rstCode;
    });
    stream.respond({ ":status": 200 });
    stream.write("first");
  };
  await against(standIn(handle), async (server) => {
    const { fetch } = pooled();
    const reader = (await fetch(server.url)).body!.getReader();
    await reader.read();
    await reader.cancel();

    await eventually(() => reset !== undefined, "the stream was reset");
    assert.equal(reset, http2.constants.NGHTTP2_CANCEL);
    assert.equal(await (await fetch(`${server.url}/next`)).text(), "next");
    assert.equal(server.connections, 1);
  });
});

check("transport: a large answer arrives whole, its flow held while the reader is behind", async () => {
  const size = 16 << 20;
  const body = new Uint8Array(size).map((_, at) => at % 251);
  const handle = (stream: http2.ServerHttp2Stream) => answer(stream, body);
  await against(standIn(handle), async (server) => {
    const { fetch } = pooled();
    const reader = (await fetch(server.url)).body!.getReader();
    const whole = new Uint8Array(size + 1);
    let length = 0;
    let read = await reader.read();
    // Behind for a while: the server waits on the flow-control window, and nothing is lost.
    await new Promise((resolve) => setTimeout(resolve, 200));
    for (; !read.done; read = await reader.read()) {
      whole.set(read.value.subarray(0, size + 1 - length), length);
      length += read.value.length;
    }

    assert.equal(length, size);
    assert.ok(whole.subarray(0, size).every((byte, at) => byte === at % 251), "the body came back otherwise");
  });
});

check("transport: a request's body is sent as given, bytes or a string, and a request without one ends with its headers", async () => {
  const handle = (stream: http2.ServerHttp2Stream, headers: http2.IncomingHttpHeaders) => {
    const ended = stream.endAfterHeaders;
    void received(stream).then((body) => {
      const said = { type: headers["content-type"] ?? null, length: headers["content-length"] ?? null, body: decoder.decode(body), ended };
      stream.respond({ ":status": 200 });
      stream.end(JSON.stringify(said));
    });
  };
  await against(standIn(handle), async (server) => {
    const { fetch } = pooled();
    const said = async (init: RequestInit) => (await fetch(server.url, { method: "POST", ...init })).json();

    assert.deepStrictEqual(await said({ body: encoder.encode("bytes"), headers: { "Content-Type": "application/proto" } }), {
      type: "application/proto",
      length: "5",
      body: "bytes",
      ended: false,
    });
    assert.deepStrictEqual(await said({ body: "text" }), { type: "text/plain;charset=UTF-8", length: "4", body: "text", ended: false });
    assert.deepStrictEqual(await said({ body: new Uint8Array() }), { type: null, length: "0", body: "", ended: true });
    assert.deepStrictEqual(await said({ method: "GET" }), { type: null, length: null, body: "", ended: true });
  });
});

check("transport: an answer's status and headers, each value of a repeated one apart, and no body where its status has none", async () => {
  const handle = (stream: http2.ServerHttp2Stream, headers: http2.IncomingHttpHeaders) => {
    stream.resume();
    if (headers[":path"] === "/empty") {
      stream.respond({ ":status": 204 }, { endStream: true });
      return;
    }
    stream.respond({ ":status": 404, "set-cookie": ["a=1", "b=2"], "x-said": "it" });
    stream.end("no such page");
  };
  await against(standIn(handle), async (server) => {
    const { fetch } = pooled();
    const missing = await fetch(server.url);
    const empty = await fetch(`${server.url}/empty`);

    assert.equal(missing.status, 404);
    assert.equal(missing.ok, false);
    assert.deepStrictEqual(missing.headers.getSetCookie(), ["a=1", "b=2"]);
    assert.equal(missing.headers.get("x-said"), "it");
    assert.equal(await missing.text(), "no such page");
    assert.equal(missing.url, `${server.url}/`);
    assert.equal(empty.status, 204);
    assert.equal(empty.body, null);
  });
});

check("transport: an answer the server compressed is decoded", async () => {
  let accepted: string | undefined;
  const handle = (stream: http2.ServerHttp2Stream, headers: http2.IncomingHttpHeaders) => {
    accepted = headers["accept-encoding"];
    answer(stream, gzipSync("decoded"), { "content-encoding": "gzip", "content-type": "text/plain" });
  };
  await against(standIn(handle), async (server) => {
    const { fetch } = pooled();
    assert.equal(await (await fetch(server.url)).text(), "decoded");
    assert.equal(accepted, "gzip, deflate, br");
  });
});

check("transport: a signal aborted before the call fails it at once, and nothing is sent", async () => {
  await against(standIn((stream) => answer(stream)), async (server) => {
    const { fetch } = pooled();
    const aborted = new AbortController();
    aborted.abort();

    const error = await failure(fetch(server.url, { signal: aborted.signal }));
    assert.equal((error as Error).name, "AbortError");
    assert.equal(server.requests, 0);
  });
});

check("transport: a signal that aborts after the call took its stream, before the call is made on it, resets the stream", async () => {
  await against(standIn((stream) => answer(stream, "late")), async (server) => {
    const { pool, streams } = pooled();
    const url = new URL(server.url);
    const headers = { ":method": "GET", ":scheme": "https", ":authority": url.host, ":path": "/" };
    const opened = await pool.open(url, headers, true, undefined);
    const aborted = new AbortController();
    const reason = new Error("aborted in between");
    aborted.abort(reason);
    const sent = { url, method: "GET", headers: new Headers(), body: undefined, signal: aborted.signal, redirect: "follow" as const };

    assert.equal(await failure(exchange(opened!, sent)), reason);
    await eventually(() => streams(server.url) === 0, "the stream was let go");
  });
});

check("transport: the signal aborts a call waiting for its answer, and resets its stream", async () => {
  let reset: number | undefined;
  const handle = (stream: http2.ServerHttp2Stream) => {
    stream.on("close", () => {
      reset = stream.rstCode;
    });
  };
  await against(standIn(handle), async (server) => {
    const { fetch } = pooled();
    const aborted = new AbortController();
    const call = fetch(server.url, { signal: aborted.signal });
    await eventually(() => server.requests === 1, "the request came");
    aborted.abort();

    const error = await failure(call);
    assert.equal((error as Error).name, "AbortError");
    await eventually(() => reset !== undefined, "the stream was reset");
    assert.equal(reset, http2.constants.NGHTTP2_CANCEL);
  });
});

check("transport: the signal aborts a body being read, and resets its stream", async () => {
  let reset: number | undefined;
  const handle = (stream: http2.ServerHttp2Stream) => {
    stream.on("close", () => {
      reset = stream.rstCode;
    });
    stream.respond({ ":status": 200 });
    stream.write("first");
  };
  await against(standIn(handle), async (server) => {
    const { fetch } = pooled();
    const aborted = new AbortController();
    const reader = (await fetch(server.url, { signal: aborted.signal })).body!.getReader();
    await reader.read();
    aborted.abort();

    const error = await failure(reader.read());
    assert.equal((error as Error).name, "AbortError");
    await eventually(() => reset !== undefined, "the stream was reset");
    assert.equal(reset, http2.constants.NGHTTP2_CANCEL);
  });
});

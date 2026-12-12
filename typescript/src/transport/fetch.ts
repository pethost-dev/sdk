/// <reference types="node" />
// The package's fetch on Node (transport/node.ts): a call of its clients over the process's
// HTTP/2 sessions (sessions.ts), as the runtime's own fetch makes it for the Connect transport,
// and its answer as a `Response` (exchange.ts).
//
// What the package's fetch does not take goes to the runtime's own fetch, `globalThis.fetch` as
// it is when the call is made, so nothing a program set up for its fetch is passed over:
//
//   - a URL that is not https, a `Request`, and a server that does not answer HTTP/2;
//   - a body other than bytes (a string, a form, a Blob, a stream: the package's Connect transports
//     send bytes), or bytes larger than `sessionBodyBytes`;
//   - every call while `globalThis.fetch` is not Node's own, as when a check or an instrumentation
//     replaced it, while an environment variable names a proxy, and while a dispatcher other than
//     undici's plain Agent is the global one (a proxy's, a mock's), which Node's fetch would call
//     through;
//   - a redirect the call follows, which Node's fetch then follows itself.
//
// What sees only what goes through undici does not see the calls the package's fetch makes: a
// subscriber of undici's diagnostics_channel, as an APM agent is, and the options of an Agent a
// program made the global dispatcher.
import type * as http2 from "node:http2";
import { exchange, hasBody, type Refusal, type Sent } from "./exchange.ts";
import type { Opened, Sessions } from "./sessions.ts";

/** The times a call is made when the server refused it unprocessed: once more, on a session with room. */
const maxTries = 2;

/**
 * The largest body sent over the process's sessions, in bytes: a larger one goes by Node's fetch,
 * on a connection of its own, as does a body other than bytes. A server lets a client send only
 * its flow-control window before it acknowledges what came, so a body of many MiB over the session
 * every call shares would go at a window a round trip, and hold the calls beside it back. A call's
 * message is far smaller than this.
 */
const sessionBodyBytes = 256 << 10;

/** The statuses that redirect, with a Location. */
const redirects = new Set([301, 302, 303, 307, 308]);

/** The headers HTTP/2 forbids in a request (RFC 9113, 8.2.2), beside `te` but for "trailers". */
const connectionSpecific = new Set(["connection", "keep-alive", "proxy-connection", "transfer-encoding", "upgrade", "host"]);

/** Where undici, and Node's fetch through it, keeps the global dispatcher. */
const dispatcherKey = Symbol.for("undici.globalDispatcher.1");

/** The environment variables of a proxy. */
const proxyVariables = ["HTTPS_PROXY", "https_proxy", "HTTP_PROXY", "http_proxy", "ALL_PROXY", "all_proxy"];

export function createFetch(sessions: Sessions): typeof globalThis.fetch {
  const deferred = deferral();

  return async function fetchOverHttp2(input: RequestInfo | URL, init?: RequestInit): Promise<Response> {
    const url = input instanceof Request || deferred() ? undefined : new URL(input);
    const body = init?.body ?? undefined;
    if (url?.protocol !== "https:" || !fitsSession(body)) return globalThis.fetch(input, init);
    init?.signal?.throwIfAborted();

    const sent: Sent = {
      url,
      method: init?.method ?? "GET",
      headers: new Headers(init?.headers),
      body,
      signal: init?.signal ?? undefined,
      redirect: init?.redirect ?? "follow",
    };
    for (let tries = 1; ; tries++) {
      const answered = await call(sessions, sent);
      if (answered === undefined) return globalThis.fetch(input, init);
      if (answered instanceof Response) return redirected(answered, sent) ? follow(answered, sent, input, init) : answered;
      if (tries === maxTries) throw new TypeError("fetch failed", { cause: answered.refused });
    }
  };
}

/** The call made once over a session: its answer, the server's refusal, or undefined = HTTP/1.1. */
async function call(sessions: Sessions, sent: Sent): Promise<Response | Refusal | undefined> {
  let opened: Opened | undefined;
  try {
    opened = await sessions.open(sent.url, outgoing(sent), !hasBody(sent), sent.signal);
  } catch (error) {
    if (sent.signal?.aborted) throw sent.signal.reason;
    throw new TypeError("fetch failed", { cause: error });
  }
  return opened && exchange(opened, sent);
}

/**
 * Whether a call goes to the runtime's own fetch, by what the program did to it. Whether
 * `globalThis.fetch` is Node's own is read once for each value it takes: Node's is a function
 * whose source loads undici from Node's internals, which no other function can.
 */
function deferral(): () => boolean {
  let seen: unknown;
  let nodesOwn = false;

  return () => {
    const { fetch } = globalThis;
    if (fetch !== seen) {
      seen = fetch;
      nodesOwn = typeof fetch === "function" && Function.prototype.toString.call(fetch).includes("internal/deps/undici");
    }
    if (!nodesOwn) return true;
    if (proxyVariables.some((name) => process.env[name])) return true;
    const dispatcher = (globalThis as Record<symbol, unknown>)[dispatcherKey];
    return dispatcher !== undefined && (dispatcher as { constructor?: { name?: string } } | null)?.constructor?.name !== "Agent";
  };
}

/**
 * Whether a body goes over the process's sessions: none, or bytes no larger than
 * sessionBodyBytes, as the package's Connect transports send.
 */
function fitsSession(body: unknown): body is Uint8Array | undefined {
  return body === undefined || (body instanceof Uint8Array && body.byteLength <= sessionBodyBytes);
}

/** The request's headers as HTTP/2 has them: its pseudo-headers, then the caller's, then fetch's defaults. */
function outgoing(sent: Sent): http2.OutgoingHttpHeaders {
  const headers: http2.OutgoingHttpHeaders = {
    ":method": sent.method,
    ":scheme": "https",
    ":authority": sent.url.host,
    ":path": `${sent.url.pathname}${sent.url.search}`,
  };
  sent.headers.forEach((value, name) => {
    if (connectionSpecific.has(name) || (name === "te" && value !== "trailers")) return;
    headers[name] = value;
  });
  // As Node's fetch sends them where the caller gave none; an answer it compresses is decoded.
  headers["accept"] ??= "*/*";
  headers["accept-encoding"] ??= "gzip, deflate, br";
  headers["user-agent"] ??= "node";
  if (sent.body instanceof Uint8Array) headers["content-length"] = sent.body.byteLength;
  return headers;
}

function redirected(response: Response, sent: Sent): boolean {
  return sent.redirect !== "manual" && redirects.has(response.status) && response.headers.has("location");
}

/** A redirect: refused when the call allows none, else the call made again by the runtime's fetch, which follows it. */
async function follow(response: Response, sent: Sent, input: RequestInfo | URL, init: RequestInit | undefined): Promise<Response> {
  await response.body?.cancel();
  if (sent.redirect === "error") {
    throw new TypeError("fetch failed", { cause: new Error(`${sent.url.href} redirected, and the call allows no redirect`) });
  }
  return globalThis.fetch(input, init);
}

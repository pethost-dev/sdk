/// <reference types="node" />
// The package's fetch on Node (transport/node.ts): a call of its clients over the process's
// HTTP/2 sessions (sessions.ts), as the runtime's own fetch makes it for the Connect transport,
// and its answer as a `Response` (exchange.ts).
//
// What the package's fetch does not take goes to the runtime's own fetch, `globalThis.fetch` as
// it is when the call is made, so nothing a program set up for its fetch is passed over:
//
//   - a URL that is not https, a `Request`, and a server that does not answer HTTP/2;
//   - a body given as a stream, or larger than `sessionBodyBytes`;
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
 * on a connection of its own, as does a body given as a stream. A sandbox's server takes 1 MiB on
 * a stream and 2 MiB on a connection before it lets a client send more, so an upload of many MiB
 * over the session every call shares would go at 2 MiB a round trip, and hold the calls beside it
 * back. A call's message is far smaller than this.
 */
const sessionBodyBytes = 256 << 10;

/** The statuses that redirect, with a Location. */
const redirects = new Set([301, 302, 303, 307, 308]);

/** The headers HTTP/2 forbids in a request (RFC 9113, 8.2.2), beside `te` but for "trailers". */
const connectionSpecific = new Set(["connection", "keep-alive", "proxy-connection", "transfer-encoding", "upgrade", "host"]);

/** The methods fetch writes in capitals whatever their case. */
const normalized = new Set(["DELETE", "GET", "HEAD", "OPTIONS", "POST", "PUT"]);

/** Where undici, and Node's fetch through it, keeps the global dispatcher. */
const dispatcherKey = Symbol.for("undici.globalDispatcher.1");

/** The environment variables of a proxy. */
const proxyVariables = ["HTTPS_PROXY", "https_proxy", "HTTP_PROXY", "http_proxy", "ALL_PROXY", "all_proxy"];

export function createFetch(sessions: Sessions): typeof globalThis.fetch {
  const deferred = deferral();

  return async function fetchOverHttp2(input: RequestInfo | URL, init?: RequestInit): Promise<Response> {
    const url = input instanceof Request || deferred() ? undefined : new URL(input);
    const body = init?.body;
    if (url?.protocol !== "https:" || body instanceof ReadableStream || (body instanceof Blob && body.size > sessionBodyBytes)) {
      return globalThis.fetch(input, init);
    }
    init?.signal?.throwIfAborted();

    const sent = await sentOf(url, init);
    if (sent.body !== undefined && sent.body.byteLength > sessionBodyBytes) return globalThis.fetch(input, init);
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

/** The call as fetch reads its arguments, its body as bytes. */
async function sentOf(url: URL, init: RequestInit | undefined): Promise<Sent> {
  const given = init?.method ?? "GET";
  const method = normalized.has(given.toUpperCase()) ? given.toUpperCase() : given;
  const headers = new Headers(init?.headers);
  const body = await bodyOf(init?.body, headers);
  if (body !== undefined && (method === "GET" || method === "HEAD")) {
    throw new TypeError("Request with GET/HEAD method cannot have body.");
  }
  return { url, method, headers, body, signal: init?.signal ?? undefined, redirect: init?.redirect ?? "follow" };
}

/**
 * A request's body as bytes: a string, a Blob, a form or a query as a Request reads it, with its
 * type. A stream never comes here: Node's fetch sends it.
 */
async function bodyOf(body: BodyInit | null | undefined, headers: Headers): Promise<Sent["body"]> {
  if (body === null || body === undefined) return undefined;
  if (body instanceof Uint8Array) return body;
  if (ArrayBuffer.isView(body)) return new Uint8Array(body.buffer, body.byteOffset, body.byteLength);
  if (body instanceof ArrayBuffer) return new Uint8Array(body);

  const read = new Request("https://body.invalid/", { method: "POST", body });
  const type = read.headers.get("content-type");
  if (type !== null && !headers.has("content-type")) headers.set("content-type", type);
  return new Uint8Array(await read.arrayBuffer());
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

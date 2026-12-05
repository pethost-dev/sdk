// What the checks of the package's fetch on Node stand on (src/transport/): servers on this host
// that stand in for the API and a sandbox's server, over HTTPS with HTTP/2, with HTTP/2 and
// HTTP/1.1 as a client's handshake picks, with HTTP/1.1 alone, and over plain HTTP, each counting
// the connections and the requests it got.
// Their certificate is trusted in this process alone, as a server's own is everywhere. And the
// fetch that calls them, with a pool of its own.
import assert from "node:assert/strict";
import * as http from "node:http";
import * as http2 from "node:http2";
import * as https from "node:https";
import type { AddressInfo } from "node:net";
import * as tls from "node:tls";
import { createFetch } from "../../dist/transport/fetch.js";
import { createLookup } from "../../dist/transport/resolve.js";
import { createSessions } from "../../dist/transport/sessions.js";

/** The stand-ins' certificate: for localhost, 127.0.0.1 and ::1, self-signed, until 2126. */
export const certificate = `-----BEGIN CERTIFICATE-----
MIIB5DCCAYmgAwIBAgIUJDnYT5ZIWPPGqqIXspG3RRTWM+swCgYIKoZIzj0EAwIw
HTEbMBkGA1UEAwwScGV0aG9zdC1zZGstY2hlY2tzMCAXDTI2MTIwNTAwMzI0NloY
DzIxMjYxMTExMDAzMjQ2WjAdMRswGQYDVQQDDBJwZXRob3N0LXNkay1jaGVja3Mw
WTATBgcqhkjOPQIBBggqhkjOPQMBBwNCAARuTddZbUS/fo7O/p1H//IMpha1gBMX
4j+fTrf7gb/+daqrTXIwmhuoFZY92Imt3vwYLFNcotX+vRIWcBF6tuX2o4GkMIGh
MB0GA1UdDgQWBBS0ZvMnnTm03E/uZWdKTOfznwohYjAfBgNVHSMEGDAWgBS0ZvMn
nTm03E/uZWdKTOfznwohYjAsBgNVHREEJTAjgglsb2NhbGhvc3SHBH8AAAGHEAAA
AAAAAAAAAAAAAAAAAAEwDAYDVR0TAQH/BAIwADAOBgNVHQ8BAf8EBAMCB4AwEwYD
VR0lBAwwCgYIKwYBBQUHAwEwCgYIKoZIzj0EAwIDSQAwRgIhAKJ/C16d0YTv0po1
ykHIhW4oFUCxGhs+Y6SgCm9akE5PAiEA42JHitTWuCCulcG3m6XJrM+yAOvMl+CB
hZup8XM9Uok=
-----END CERTIFICATE-----
`;

/** Its key: it guards nothing but these checks. */
const key = `-----BEGIN PRIVATE KEY-----
MIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQg7KccT1B+VK10CDef
pC4j4QVU4ozKg4yTRV16wGrLn0ihRANCAARuTddZbUS/fo7O/p1H//IMpha1gBMX
4j+fTrf7gb/+daqrTXIwmhuoFZY92Imt3vwYLFNcotX+vRIWcBF6tuX2
-----END PRIVATE KEY-----
`;

let trusted = false;

/** Trusts the stand-ins' certificate in this process: Node's default CAs, and it. */
export function trustStandIns(): void {
  if (trusted) return;
  tls.setDefaultCACertificates([...tls.getCACertificates("default"), certificate]);
  trusted = true;
}

/** A server on this host, and what it counted. */
export interface StandIn {
  /** Its origin: `https://localhost:<port>`, or the host it was given. */
  url: string;
  /** The TLS connections it accepted, or the TCP ones of plain HTTP. */
  connections: number;
  /** The requests it got. */
  requests: number;
  /** Its HTTP/2 sessions open: what a check sends a GOAWAY on. */
  sessions: Set<http2.ServerHttp2Session>;
  /** Ends every connection at once, as a network that drops them. */
  drop(): void;
  /** Ends every connection, and stops listening. */
  close(): Promise<void>;
}

/** How an HTTP/2 stand-in answers a request. */
export type Handler = (stream: http2.ServerHttp2Stream, headers: http2.IncomingHttpHeaders, session: http2.ServerHttp2Session) => void;

/** An HTTPS server that speaks HTTP/2 alone, with the settings given. */
export async function standIn(handle: Handler, options: { host?: string; settings?: http2.Settings } = {}): Promise<StandIn> {
  const server = http2.createSecureServer({ key, cert: certificate, ...(options.settings ? { settings: options.settings } : {}) });
  const made = counted(server, options.host ?? "localhost", "https");
  server.on("session", (session) => {
    made.sessions.add(session);
    session.on("close", () => made.sessions.delete(session));
    session.on("error", () => {});
  });
  server.on("stream", (stream, headers, _flags) => {
    made.requests++;
    stream.on("error", () => {});
    handle(stream, headers, stream.session as http2.ServerHttp2Session);
  });
  return listen(server, made);
}

/** An HTTPS server that speaks HTTP/2 and HTTP/1.1, as a client's handshake picks, as most servers do: HTTP/2 to `handle`, HTTP/1.1 to `http1`. */
export async function dualStandIn(handle: Handler, http1: http.RequestListener): Promise<StandIn & { http1Requests: number }> {
  const overHttp2 = http2.createServer();
  const overHttp1 = http.createServer((request, response) => {
    made.requests++;
    made.http1Requests++;
    http1(request, response);
  });
  const server = tls.createServer({ key, cert: certificate, ALPNProtocols: ["h2", "http/1.1"] }, (socket) => {
    (socket.alpnProtocol === "h2" ? overHttp2 : overHttp1).emit("connection", socket);
  });
  const made = Object.assign(counted(server, "localhost", "https"), { http1Requests: 0 });
  overHttp2.on("session", (session) => {
    made.sessions.add(session);
    session.on("close", () => made.sessions.delete(session));
    session.on("error", () => {});
  });
  overHttp2.on("stream", (stream, headers) => {
    made.requests++;
    stream.on("error", () => {});
    handle(stream, headers, stream.session as http2.ServerHttp2Session);
  });
  await listen(server, made);
  return made;
}

/** An HTTPS server that speaks HTTP/1.1 alone, as a server without HTTP/2 answers its handshake. */
export async function http1StandIn(handle: http.RequestListener): Promise<StandIn> {
  const server = https.createServer({ key, cert: certificate, ALPNProtocols: ["http/1.1"] }, (request, response) => {
    made.requests++;
    handle(request, response);
  });
  const made = counted(server, "localhost", "https");
  return listen(server, made);
}

/** A server of plain HTTP. */
export async function plainStandIn(handle: http.RequestListener): Promise<StandIn> {
  const server = http.createServer((request, response) => {
    made.requests++;
    handle(request, response);
  });
  const made = counted(server, "localhost", "http");
  return listen(server, made);
}

/** A stand-in's counts, kept as its server's connections come. */
function counted(server: Listening, host: string, scheme: string): StandIn & { host: string; scheme: string; server: typeof server } {
  const sockets = new Set<{ destroy(): void }>();
  const made = {
    host,
    scheme,
    server,
    url: "",
    connections: 0,
    requests: 0,
    sessions: new Set<http2.ServerHttp2Session>(),
    drop() {
      for (const socket of sockets) socket.destroy();
    },
    async close() {
      for (const session of made.sessions) session.destroy();
      made.drop();
      await new Promise<void>((resolve) => server.close(() => resolve()));
    },
  };
  server.on(scheme === "https" ? "secureConnection" : "connection", (socket: { destroy(): void; once(event: "close", listener: () => void): void }) => {
    made.connections++;
    sockets.add(socket);
    socket.once("close", () => sockets.delete(socket));
  });
  return made;
}

/** A stand-in's server. */
type Listening = http.Server | https.Server | http2.Http2SecureServer | tls.Server;

async function listen(server: Listening, made: ReturnType<typeof counted>): Promise<StandIn> {
  const bind = made.host === "localhost" ? "127.0.0.1" : made.host;
  await new Promise<void>((resolve) => server.listen(0, bind, resolve));
  const { port } = server.address() as AddressInfo;
  made.url = `${made.scheme}://${made.host}:${port}`;
  return made;
}

/** Answers a request with a status, headers and the bytes given, once the request's body has come. */
export function answer(stream: http2.ServerHttp2Stream, body: Uint8Array | string = "", headers: http2.OutgoingHttpHeaders = {}): void {
  const respond = () => {
    if (stream.destroyed) return;
    stream.respond({ ":status": 200, "content-type": "application/proto", ...headers });
    stream.end(body);
  };
  if (stream.readableEnded) return respond();
  stream.once("end", respond);
  stream.resume();
}

/** The request's body, as the stand-in received it. */
export function received(stream: http2.ServerHttp2Stream): Promise<Uint8Array> {
  return new Promise((resolve, reject) => {
    const chunks: Buffer[] = [];
    stream.on("data", (chunk: Buffer) => chunks.push(chunk));
    stream.once("end", () => resolve(new Uint8Array(Buffer.concat(chunks))));
    stream.once("error", reject);
  });
}

/** Resolves once `ready` holds, looked at every few milliseconds, or fails after a second. */
export async function eventually(ready: () => boolean, what: string): Promise<void> {
  for (const started = Date.now(); !ready(); await new Promise((resolve) => setTimeout(resolve, 5))) {
    if (Date.now() - started > 1000) throw new Error(`${what}: not after a second`);
  }
}

/**
 * A response with a field no version of the SDK has: what a stream yields as a response with
 * nothing set, where one of no bytes would be the API's pulse, which no loop sees.
 */
export const newerMessage = new Uint8Array([0xf8, 0x7f, 0x01]);

/** Answers a stream of the Connect protocol: `send` writes a response in its envelope, `end` the last envelope. */
export function streaming(stream: http2.ServerHttp2Stream): { send(message: Uint8Array): void; end(): void } {
  stream.resume();
  stream.respond({ ":status": 200, "content-type": "application/connect+proto" });
  return {
    send: (message) => stream.write(envelope(0, message)),
    end: () => stream.end(envelope(2, new TextEncoder().encode("{}"))),
  };
}

/** A message as a stream holds it: a byte of flags, four of the length, the message. */
function envelope(flags: number, message: Uint8Array): Uint8Array {
  const out = new Uint8Array(5 + message.length);
  out[0] = flags;
  new DataView(out.buffer).setUint32(1, message.length);
  out.set(message, 5);
  return out;
}

/** A fetch with a pool of its own, the pool, and the sessions it holds to a URL. */
export function pooled() {
  trustStandIns();
  const sessions = createSessions(createLookup());
  return {
    fetch: createFetch(sessions),
    pool: sessions,
    sessions: (url: string) => sessions.count(new URL(url)).sessions,
    streams: (url: string) => sessions.count(new URL(url)).streams,
  };
}

/** Runs a check against a stand-in, which is closed after it. */
export async function against<Server extends StandIn>(made: Promise<Server>, run: (server: Server) => Promise<void>): Promise<void> {
  const server = await made;
  try {
    await run(server);
  } finally {
    await server.close();
  }
}

/** The error a promise rejects with; one that resolves fails the check. */
export async function failure(promise: Promise<unknown>): Promise<unknown> {
  try {
    await promise;
  } catch (error) {
    return error;
  }
  throw new assert.AssertionError({ message: "it did not fail" });
}

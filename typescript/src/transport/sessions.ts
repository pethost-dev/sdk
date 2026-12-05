/// <reference types="node" />
// The HTTP/2 sessions of the package's fetch on Node (transport/node.ts): one pool for the whole
// process, whichever client calls, so that a hundred clients made at once share one connection to
// the API and one to each sandbox's server, where Node's own fetch opened a connection, a lookup
// and a handshake for each call. An origin, `https://host[:port]`, has as few sessions as its
// streams need: a new one only when every session is full by the server's settings, and one
// connection at a time for all the calls that wait on it.
//
// A server that does not answer HTTP/2 when its handshake offers it is remembered, and its calls
// go to the runtime's own fetch (fetch.ts). A session with no stream open holds nothing of the
// process: it is unref'd, so a program that has made its calls exits, and it is closed after a
// minute without one.
import * as dns from "node:dns";
import * as http2 from "node:http2";
import { clearTimeout, setTimeout } from "node:timers";
import type * as tls from "node:tls";
import { handshake, unreachableBy } from "./handshake.ts";
import type { Lookup } from "./resolve.ts";

/** How long a session with no stream open stays for the next one, in milliseconds. */
const idleMs = 60_000;

/**
 * The streams a session is given before the server's settings say how many it takes, when no
 * earlier session to its origin learnt it: the least RFC 9113 advises a server to allow. A call
 * beyond them waits for the settings, which come within a round trip, sooner than a new
 * connection would. Beyond what a server allows, a stream waits in its session until another
 * ends.
 */
const assumedStreams = 100;

/**
 * The sessions one call may see end before it finds room in one, before it fails: each closed, or
 * was sent a GOAWAY, while the call waited for it. A session that the streams of other calls
 * filled is no failure, and is not counted.
 */
const lostPerCall = 3;

/**
 * The flow-control windows the package asks of a server, in bytes: each stream's, and the
 * connection's. HTTP/2's default of 64 KiB would hold a large answer to 64 KiB per round trip.
 */
const streamWindow = 4 << 20;
const sessionWindow = 32 << 20;

/** A stream opened, and whether the server refused it before it did anything. */
export interface Opened {
  stream: http2.ClientHttp2Stream;
  /**
   * Whether the server never processed the stream, which may then be sent again: it was refused
   * (REFUSED_STREAM), never sent, or above the last stream a GOAWAY said the server processed.
   */
  refused(): boolean;
}

/** The process's sessions. */
export interface Sessions {
  /**
   * A stream to the URL's origin with the request's headers, on a session with room for it;
   * undefined = the origin does not answer HTTP/2. It waits for a connection when every session
   * is full, and fails when the connection fails, or the signal aborts, with its reason. With
   * `endStream`, the headers end the request: it has no body.
   */
  open(url: URL, headers: http2.OutgoingHttpHeaders, endStream: boolean, signal: AbortSignal | undefined): Promise<Opened | undefined>;
  /** The sessions open to the URL's origin, and their streams open: what the checks count. */
  count(url: URL): { sessions: number; streams: number };
}

/** A session of the pool, and what it counts. */
interface Held {
  session: http2.ClientHttp2Session;
  /**
   * Its connection, which holds the process up while a stream is open, and only then. A session
   * a GOAWAY ended still waits for the server to close it, and a destroyed session refs nothing,
   * so the connection is ref'd and unref'd itself.
   */
  socket: tls.TLSSocket;
  /** The streams open on it. */
  active: number;
  /** The streams it is given until the server's settings come. */
  assumed: number;
  /** The server's settings have come: its limit of streams is known. */
  settled: boolean;
  /** Settles when they come, or a GOAWAY or the session's close comes first. */
  settling: Promise<void>;
  /** It takes no more streams: a GOAWAY came, or a request on it found it closing. */
  retired: boolean;
  /**
   * The last stream the server said it processed, by a GOAWAY: a stream above it was not, and
   * may be sent again. Only a GOAWAY sets it.
   */
  lastStreamId?: number;
  /** Closes it once it has had no stream open for idleMs. */
  idle?: NodeJS.Timeout;
}

/** An origin's sessions, and what the pool learnt of it. */
interface Origin {
  held: Held[];
  /** The connection being made, which every call that finds no room waits for: its session; undefined = HTTP/1.1. */
  opening?: Promise<Held | undefined>;
  /** The server answered its handshake without HTTP/2. */
  http1: boolean;
  /** The streams its server's settings last allowed a session at once. */
  streams?: number;
  /** The DNS servers' addresses could not be reached: the system's own lookup is used. */
  systemLookup: boolean;
}

export function createSessions(names: Lookup): Sessions {
  const origins = new Map<string, Origin>();

  function originOf(url: URL): Origin {
    let origin = origins.get(url.origin);
    if (!origin) {
      origin = { held: [], http1: false, systemLookup: false };
      origins.set(url.origin, origin);
    }
    return origin;
  }

  /** A session of the origin with room for one more stream, counted as taken; undefined = HTTP/1.1. */
  async function take(origin: Origin, url: URL): Promise<Held | undefined> {
    let lost = 0;
    for (;;) {
      if (origin.http1) return undefined;
      const held = origin.held.find(hasRoom);
      if (held) {
        taken(held);
        return held;
      }

      const waited = await room(origin, url);
      if (waited && !usable(waited) && ++lost === lostPerCall) {
        throw new Error(`${url.origin} closed every connection before it took a stream`);
      }
    }
  }

  /**
   * Waits for the origin to have room: for the settings of a session that has none yet, which may
   * allow more streams than it was given, else for a new connection, which the calls that wait
   * share. The session waited for; undefined = the origin answers HTTP/1.1.
   */
  async function room(origin: Origin, url: URL): Promise<Held | undefined> {
    const unsettled = origin.held.find((one) => !one.settled && usable(one));
    if (unsettled) {
      await unsettled.settling;
      return unsettled;
    }
    origin.opening ??= connect(origin, url).finally(() => {
      origin.opening = undefined;
    });
    return origin.opening;
  }

  /** A new session to the origin, added to its sessions; undefined = the origin is marked as HTTP/1.1. */
  async function connect(origin: Origin, url: URL): Promise<Held | undefined> {
    const socket = await reach(origin, url);
    if (socket.alpnProtocol !== "h2") {
      socket.destroy();
      origin.http1 = true;
      return undefined;
    }

    const session = http2.connect(url.origin, {
      createConnection: () => socket,
      settings: { enablePush: false, initialWindowSize: streamWindow },
    });
    let settle = () => {};
    const settling = new Promise<void>((resolve) => {
      settle = resolve;
    });
    const held: Held = { session, socket, active: 0, assumed: origin.streams ?? assumedStreams, settled: false, settling, retired: false };
    session.once("connect", () => session.setLocalWindowSize(sessionWindow));
    session.on("remoteSettings", (settings: http2.Settings) => {
      held.settled = true;
      origin.streams = settings.maxConcurrentStreams;
      settle();
    });
    // It takes no more streams: a call that waits for its settings looks for another session at once.
    session.on("goaway", (_code: number, lastStreamId: number) => {
      held.lastStreamId = lastStreamId;
      retire(origin, held);
      settle();
    });
    // Its streams fail with it, each with the error.
    session.on("error", () => {});
    session.once("close", () => {
      settle();
      clearTimeout(held.idle);
      retire(origin, held);
    });
    origin.held.push(held);
    idle(held);
    return held;
  }

  /**
   * A TLS connection to the origin. When the addresses the DNS servers gave cannot be reached,
   * as an IPv4 address on a network without IPv4, the system's lookup is asked again, and from
   * then on for the origin.
   */
  async function reach(origin: Origin, url: URL): Promise<tls.TLSSocket> {
    if (origin.systemLookup) return handshake(url, dns.lookup);
    try {
      return await handshake(url, names.lookup);
    } catch (error) {
      if (!unreachableBy(error)) throw error;
      origin.systemLookup = true;
      return handshake(url, dns.lookup);
    }
  }

  async function open(url: URL, headers: http2.OutgoingHttpHeaders, endStream: boolean, signal: AbortSignal | undefined): Promise<Opened | undefined> {
    const origin = originOf(url);
    for (let tries = 1; ; tries++) {
      const held = await abortable(take(origin, url), signal, (given) => given && release(given));
      if (!held) return undefined;

      let stream: http2.ClientHttp2Stream;
      try {
        stream = held.session.request(headers, { endStream });
      } catch (error) {
        release(held);
        if (!gone(error) || tries === lostPerCall) throw error;
        // The session began to close after it was taken: another one is taken. Its streams open
        // are left as they are: nothing says the server did not process them.
        retire(origin, held);
        continue;
      }
      stream.once("close", () => release(held));
      return { stream, refused: () => refusedOn(held, stream) };
    }
  }

  function count(url: URL): { sessions: number; streams: number } {
    const held = origins.get(url.origin)?.held ?? [];
    return { sessions: held.length, streams: held.reduce((streams, one) => streams + one.active, 0) };
  }

  return { open, count };
}

/** The errors of a request on a session that takes no more streams. */
const goneCodes = new Set(["ERR_HTTP2_GOAWAY_SESSION", "ERR_HTTP2_INVALID_SESSION", "ERR_HTTP2_OUT_OF_STREAMS"]);

function gone(error: unknown): boolean {
  return goneCodes.has(String((error as { code?: unknown }).code));
}

/** Whether a session takes streams: open, and not retired. */
function usable(held: Held): boolean {
  return !held.session.closed && !held.session.destroyed && !held.retired;
}

/** A session takes no more streams, and leaves the pool: those it has end on their own. */
function retire(origin: Origin, held: Held): void {
  held.retired = true;
  const at = origin.held.indexOf(held);
  if (at >= 0) origin.held.splice(at, 1);
}

/** Whether a session takes another stream now: usable, and below the server's limit. */
function hasRoom(held: Held): boolean {
  if (!usable(held)) return false;
  const limit = held.settled ? (held.session.remoteSettings.maxConcurrentStreams ?? assumedStreams) : held.assumed;
  return held.active < Math.max(1, limit);
}

/** A stream is taken on the session: a session with a stream open holds the process up. */
function taken(held: Held): void {
  if (held.active++ > 0) return;
  clearTimeout(held.idle);
  held.socket.ref();
}

/** A stream of the session ended. */
function release(held: Held): void {
  if (--held.active === 0) idle(held);
}

/** A session with no stream open: it holds the process up no more, and closes in idleMs unless taken. */
function idle(held: Held): void {
  held.socket.unref();
  if (held.session.closed) return;
  held.idle = setTimeout(() => held.session.close(), idleMs).unref();
}

function refusedOn(held: Held, stream: http2.ClientHttp2Stream): boolean {
  if (stream.rstCode === http2.constants.NGHTTP2_REFUSED_STREAM || stream.id === undefined) return true;
  return held.lastStreamId !== undefined && stream.id > held.lastStreamId;
}

/**
 * What `waited` gives, or the signal's reason as soon as it aborts. A value given after the abort
 * is handed to `undo`: the connection a call waited for stays for the calls that come after it.
 */
function abortable<T>(waited: Promise<T>, signal: AbortSignal | undefined, undo: (value: T) => void): Promise<T> {
  if (!signal) return waited;
  return new Promise((resolve, reject) => {
    const aborted = () => {
      reject(signal.reason);
      waited.then(undo, () => {});
    };
    if (signal.aborted) {
      aborted();
      return;
    }
    signal.addEventListener("abort", aborted, { once: true });
    waited.then(
      (value) => {
        signal.removeEventListener("abort", aborted);
        resolve(value);
      },
      (error: unknown) => {
        signal.removeEventListener("abort", aborted);
        reject(error);
      },
    );
  });
}

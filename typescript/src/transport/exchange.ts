/// <reference types="node" />
// One call over an HTTP/2 stream of the package's fetch on Node (fetch.ts): its body sent, and its
// answer as a `Response`, as the runtime's own fetch gives it: the body read as it arrives, with
// the stream's flow held while the reader is behind, and decoded as the server compressed it.
//
// A call that fails before its answer fails as Node's fetch fails one, a TypeError with the cause;
// a body that fails after it errors its reader with "terminated". The call's signal resets the
// stream (RST_STREAM, CANCEL) whenever it aborts, before or after the answer, and even before the
// call is given the stream, and the call or its body then fails with the signal's reason. A body
// that fails or is cancelled resets its stream too, so that it holds no room in its session. A
// stream that receives nothing for five minutes fails, as Node's fetch gives up on an answer or a
// body that long silent.
import * as http2 from "node:http2";
import type { Readable } from "node:stream";
import * as zlib from "node:zlib";
import type { Opened } from "./sessions.ts";

/** A call as fetch.ts makes it. */
export interface Sent {
  url: URL;
  /** As the call gives it: POST, from the package's Connect transports. */
  method: string;
  headers: Headers;
  /** Its body: bytes, which may be sent again. */
  body: Uint8Array | undefined;
  signal: AbortSignal | undefined;
  redirect: RequestRedirect;
}

/** A call the server refused before it processed it, with what it failed with: it may be made again. */
export interface Refusal {
  refused: unknown;
}

/** How long a stream may receive nothing, in milliseconds: Node's fetch's limit on an answer's headers and on its body. */
const quietMs = 300_000;

/** The statuses whose answer has no body. */
const bodiless = new Set([101, 204, 205, 304]);

const { NGHTTP2_CANCEL } = http2.constants;

/** Whether the call sends a body: one of no bytes is not sent, and its headers end the request. */
export function hasBody(sent: Sent): boolean {
  return sent.body !== undefined && sent.body.byteLength > 0;
}

/** The call over the stream: its answer, or the server's refusal of it unprocessed. */
export function exchange({ stream, refused }: Opened, sent: Sent): Promise<Response | Refusal> {
  const { signal } = sent;
  return new Promise((resolve, reject) => {
    let responded = false;
    let failure: unknown;
    stream.on("error", (error) => {
      failure ??= error;
    });
    if (signal?.aborted) {
      stream.close(NGHTTP2_CANCEL);
      reject(signal.reason);
      return;
    }

    const abort = () => stream.close(NGHTTP2_CANCEL);
    signal?.addEventListener("abort", abort, { once: true });
    stream.setTimeout(quietMs, () => {
      stream.destroy(Object.assign(new Error(`nothing came for ${quietMs / 1000} s`), { code: "ETIMEDOUT" }));
    });

    stream.once("response", (headers) => {
      // A stream its signal reset: its close fails the call.
      if (signal?.aborted) return;
      try {
        resolve(responseOf(stream, headers, sent));
        responded = true;
      } catch (error) {
        stream.destroy(error instanceof Error ? error : new Error(String(error)));
      }
    });
    stream.once("close", () => {
      signal?.removeEventListener("abort", abort);
      if (responded) return;
      const cause = failure ?? new Error(`the stream closed with code ${stream.rstCode} before an answer`);
      if (signal?.aborted) reject(signal.reason);
      else if (refused()) resolve({ refused: cause });
      else reject(new TypeError("fetch failed", { cause }));
    });

    if (hasBody(sent)) stream.end(sent.body);
  });
}

/** The answer whose headers came, its body still to come. */
function responseOf(stream: http2.ClientHttp2Stream, headers: http2.IncomingHttpHeaders & http2.IncomingHttpStatusHeader, sent: Sent): Response {
  const status = headers[":status"] ?? 0;
  const empty = sent.method === "HEAD" || bodiless.has(status);
  const body = empty ? null : bodyOf(stream, headers["content-encoding"], sent.signal);
  const response = new Response(body, { status, headers: headersOf(headers) });
  if (empty) stream.resume();
  Object.defineProperty(response, "url", { value: sent.url.href });
  return response;
}

/** The answer's headers, each value of one repeated, as a `set-cookie`, apart. */
function headersOf(incoming: http2.IncomingHttpHeaders): Headers {
  const headers = new Headers();
  for (const [name, value] of Object.entries(incoming)) {
    if (name.startsWith(":") || value === undefined) continue;
    for (const one of Array.isArray(value) ? value : [value]) headers.append(name, String(one));
  }
  return headers;
}

/**
 * The stream's body, read as it comes: a chunk at a time is held for the reader, and the stream
 * is paused until it reads it, so the server's flow waits for a reader that is behind.
 */
function bodyOf(stream: http2.ClientHttp2Stream, encoding: string | undefined, signal: AbortSignal | undefined): ReadableStream<Uint8Array> {
  const source = decoded(stream, encoding);
  let body: ReadableStreamDefaultController<Uint8Array> | undefined;
  let settled = false;

  /** Whether the body ends now: once, whole, failed or cancelled. */
  function settles(): boolean {
    if (settled) return false;
    settled = true;
    signal?.removeEventListener("abort", aborted);
    return true;
  }
  /** Resets the stream unless it ended, and lets its decoder go: a body read no further holds no room in its session. */
  function stop(): void {
    if (!stream.closed) stream.close(NGHTTP2_CANCEL);
    if (source !== stream) source.destroy();
  }
  function finish(): void {
    if (settles()) body?.close();
  }
  function fail(error: unknown): void {
    if (!settles()) return;
    body?.error(signal?.aborted ? signal.reason : new TypeError("terminated", { cause: error }));
    stop();
  }
  // A stream its signal resets ends as if its body were whole: the reader gets the signal's reason.
  function aborted(): void {
    fail(signal?.reason);
  }

  return new ReadableStream<Uint8Array>({
    start(controller) {
      body = controller;
      if (signal?.aborted) return aborted();
      signal?.addEventListener("abort", aborted, { once: true });
      source.on("data", (chunk: Buffer) => {
        if (settled) return;
        controller.enqueue(new Uint8Array(chunk.buffer, chunk.byteOffset, chunk.byteLength));
        if ((controller.desiredSize ?? 0) <= 0) source.pause();
      });
      source.once("end", finish);
      source.once("error", fail);
      source.once("close", () => fail(new Error("the stream closed before its body ended")));
    },
    pull() {
      source.resume();
    },
    cancel() {
      settles();
      stop();
    },
  });
}

/** The stream as the server's encoding of its body is decoded, by what Node's fetch decodes; the stream itself when it is not encoded. */
function decoded(stream: http2.ClientHttp2Stream, encoding: string | undefined): Readable {
  const decoder = decoderOf(encoding);
  if (!decoder) return stream;
  stream.on("error", (error) => decoder.destroy(error));
  stream.once("close", () => {
    if (!stream.readableEnded) decoder.destroy(new Error("the stream closed before its body ended"));
  });
  return stream.pipe(decoder);
}

function decoderOf(encoding: string | undefined): zlib.Gunzip | zlib.Inflate | zlib.BrotliDecompress | undefined {
  switch (encoding?.trim().toLowerCase()) {
    case "gzip":
    case "x-gzip":
      // As lenient as Node's fetch with a body cut short at its end.
      return zlib.createGunzip({ flush: zlib.constants.Z_SYNC_FLUSH, finishFlush: zlib.constants.Z_SYNC_FLUSH });
    case "deflate":
      return zlib.createInflate();
    case "br":
      return zlib.createBrotliDecompress();
    default:
      return undefined;
  }
}

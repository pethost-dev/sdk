/// <reference types="node" />
// The fetch a client calls on Node when its options give none: the package's own, over HTTP/2,
// one for the whole process. Node's own fetch opens an HTTP/1.1 connection for each call made
// while the others are open, each after a lookup that waits in the four threads of libuv's pool:
// a hundred calls at once made a hundred lookups, handshakes and connections, the lookups alone
// more than a second. This one makes one connection to each server, shared by every client of
// the process and every call at once, after one lookup off that pool (sessions.ts, resolve.ts),
// and goes to Node's own fetch wherever it cannot or should not (fetch.ts). The npm package's
// `imports` gives this module to Node alone; every other runtime has default.ts.
import { createFetch } from "./fetch.ts";
import { createLookup } from "./resolve.ts";
import { createSessions } from "./sessions.ts";

/** The package's own fetch over HTTP/2, which every client of the process shares. */
export const fetch: typeof globalThis.fetch | undefined = createFetch(createSessions(createLookup()));

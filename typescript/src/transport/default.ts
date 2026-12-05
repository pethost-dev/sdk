// The fetch a client calls when its options give none, in every runtime but Node: none of the
// package's own, so that its transport calls the runtime's fetch, as it always has. Browsers,
// workers, Deno and Bun each pool their connections and find their names themselves. The npm
// package's `imports` gives this module to every runtime but Node (node.ts), so a bundler for a
// browser or a worker never reads node:http2, and JSR's gives it to all of them.

/** None: the client calls the runtime's own fetch. */
export const fetch: typeof globalThis.fetch | undefined = undefined;

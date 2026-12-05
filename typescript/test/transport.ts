// The checks of the fetch a client calls when its options give none (src/transport/): which one
// each runtime has, and on Node, the package's own over HTTP/2, against servers on this host
// (transport/). The checks of every other file give a client a fetch of their own.
import assert from "node:assert/strict";
import * as network from "#transport";
import { check } from "./checks.ts";

const onNode = globalThis.navigator?.userAgent?.startsWith("Node.js/") ?? false;

check(`transport: ${onNode ? "Node has the package's own fetch" : "a runtime but Node has its own fetch"}`, async () => {
  assert.equal(typeof network.fetch, onNode ? "function" : "undefined");
});

if (onNode) {
  // The servers the checks call are on this host: a proxy the environment names would be
  // passed over by the package's fetch (failures.ts's check of that sets one itself).
  for (const name of ["HTTPS_PROXY", "https_proxy", "HTTP_PROXY", "http_proxy", "ALL_PROXY", "all_proxy"]) delete process.env[name];
  await import("./transport/resolve.ts");
  await import("./transport/fetch.ts");
  await import("./transport/failures.ts");
  await import("./transport/clients.ts");
  await import("./transport/exit.ts");
}

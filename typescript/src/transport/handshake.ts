/// <reference types="node" />
// The TLS connections of the package's sessions on Node (sessions.ts): a handshake that offers
// HTTP/2 and HTTP/1.1, by which a server says which it speaks, given as long as Node's own fetch
// gives one to be made.
import * as net from "node:net";
import { clearTimeout, setTimeout } from "node:timers";
import * as tls from "node:tls";

/** How long a connection may take to be made, in milliseconds: as long as Node's own fetch gives one. */
const connectMs = 10_000;

/** The errors of a connection to an address this host has no route to: an IPv4 one on a network without IPv4. */
const unreachable = new Set(["ENETUNREACH", "EHOSTUNREACH", "EADDRNOTAVAIL", "EAFNOSUPPORT"]);

/** A TLS connection to the URL's host that offers HTTP/2 and HTTP/1.1, its addresses found by `lookup`. */
export function handshake(url: URL, lookup: net.LookupFunction): Promise<tls.TLSSocket> {
  const host = url.hostname.replace(/^\[(.*)\]$/, "$1");
  return new Promise((resolve, reject) => {
    const socket = tls.connect({
      host,
      port: Number(url.port) || 443,
      ...(net.isIP(host) ? {} : { servername: host }),
      ALPNProtocols: ["h2", "http/1.1"],
      lookup,
    });
    socket.setKeepAlive(true, 60_000);
    // The connection holds the process up while it is made; the timer need not.
    const timer = setTimeout(() => {
      const late = Object.assign(new Error(`connecting to ${url.host} took over ${connectMs / 1000} s`), { code: "ETIMEDOUT" });
      socket.destroy(late);
    }, connectMs).unref();
    socket.once("secureConnect", () => {
      clearTimeout(timer);
      resolve(socket);
    });
    socket.once("close", () => {
      clearTimeout(timer);
      reject(new Error(`the connection to ${url.host} closed before its handshake`));
    });
    // Kept on the socket after the handshake: an error the session does not take is let go here.
    socket.on("error", (error) => {
      clearTimeout(timer);
      reject(error);
    });
  });
}

/** Whether a connection failed for want of a route to its addresses, by one error or by each of several. */
export function unreachableBy(error: unknown): boolean {
  const failed = error as { code?: unknown; errors?: unknown };
  if (typeof failed.code === "string" && unreachable.has(failed.code)) return true;
  return Array.isArray(failed.errors) && failed.errors.length > 0 && failed.errors.every(unreachableBy);
}

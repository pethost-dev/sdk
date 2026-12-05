/// <reference types="node" />
// The addresses the package's fetch on Node connects to (transport/node.ts), found off the thread
// pool that Node's own lookup, getaddrinfo, waits in. That pool has four threads by default: a
// hundred connections opened at once each waited behind the lookups of the others, a second and
// more, before its handshake began. Here a name is asked of the DNS servers by c-ares, which Node
// runs on its event loop: once for all the connections that want it at the same time, and its
// answer is kept as long as its TTL says, within bounds.
//
// The A records first, and the AAAA records only for a name that has none: Pethost's servers have
// A records alone, and asking for both would wait on the second answer too. A client on a network
// without IPv4 is sessions.ts's to notice, by the address it cannot reach.
//
// Only a name the DNS answers is asked so. One the system may answer otherwise goes to Node's own
// lookup, as Node's own fetch would send it: an IP literal, localhost and the names under it, a
// .local name, a name of one label, a name the hosts file has. So does every name the DNS servers
// fail to answer, which Node's lookup then answers, or fails as Node's own fetch would. A server
// that does not answer is given 2.5 s, once, well within the 10 s a connection has; and when the
// servers fail otherwise than by saying the name has no such records, the next name is asked of a
// resolver made again, which reads the system's DNS servers again (/etc/resolv.conf), as a laptop
// that moved to another network has.
import * as dns from "node:dns";
import { readFile } from "node:fs/promises";
import * as net from "node:net";

/** An address of a name, and its family. */
export interface Address {
  address: string;
  family: 4 | 6;
}

/** What the DNS servers are asked through: a `dns.promises.Resolver`, or a check's stand-in. */
export interface Resolver {
  resolve4(hostname: string, options: { ttl: true }): Promise<dns.RecordWithTtl[]>;
  resolve6(hostname: string, options: { ttl: true }): Promise<dns.RecordWithTtl[]>;
}

/** What a lookup asks: each part has a default, and a check gives its own. */
export interface LookupParts {
  /** Makes the resolver, when it is first asked. */
  resolver?: () => Resolver;
  /** Node's own lookup: getaddrinfo, which reads the hosts file and the system's other sources. */
  system?: (hostname: string) => Promise<Address[]>;
  /** The names the hosts file has, lowercase. */
  hostsFile?: () => Promise<Set<string>>;
  /** The time, in milliseconds. */
  now?: () => number;
}

/** The names to addresses of the package's connections. */
export interface Lookup {
  /** The addresses of a name, IPv4 first. */
  resolve(hostname: string): Promise<Address[]>;
  /** The same as the `lookup` option of `net.connect` and `tls.connect` takes it. */
  lookup: net.LookupFunction;
}

/** The least and the most an answer is kept, in seconds, whatever its TTL says. */
const minTtl = 10;
const maxTtl = 300;

/** How long the hosts file's names are kept before it is read again, in milliseconds. */
const hostsFileMs = 60_000;

/** Above this many answers kept, those that expired are let go. */
const keptAnswers = 256;

/** How long a DNS server is given to answer, in milliseconds, and how many times it is asked. */
const askMs = 2_500;
const askTimes = 1;

/** The errors of DNS servers that answered: the name has no records of the kind, or does not exist. */
const answered = new Set<string>([dns.NODATA, dns.NOTFOUND]);

export function createLookup(parts: LookupParts = {}): Lookup {
  const system = parts.system ?? systemLookup;
  const now = parts.now ?? Date.now;
  const hostsFile = keptFor(hostsFileMs, parts.hostsFile ?? namesOfHostsFile, now);
  const makeResolver = parts.resolver ?? (() => new dns.promises.Resolver({ timeout: askMs, tries: askTimes }));
  let resolver: Resolver | undefined;

  const kept = new Map<string, { addresses: Address[]; expires: number }>();
  const asking = new Map<string, Promise<Address[]>>();

  /** Asks the DNS servers for the A records, then for the AAAA records when there are none. */
  async function ask(name: string): Promise<Address[]> {
    const asked = (resolver ??= makeResolver());
    try {
      return keep(name, await asked.resolve4(name, { ttl: true }), 4);
    } catch (error) {
      if (codeOf(error) !== dns.NODATA) return failed(asked, name, error);
    }
    try {
      return keep(name, await asked.resolve6(name, { ttl: true }), 6);
    } catch (error) {
      return failed(asked, name, error);
    }
  }

  /** A name the DNS servers did not answer: Node's lookup's, and the resolver is made again unless they said the name has no records. */
  function failed(asked: Resolver, name: string, error: unknown): Promise<Address[]> {
    if (!answered.has(codeOf(error)) && resolver === asked) resolver = undefined;
    return system(name);
  }

  /** Keeps an answer for its TTL, within bounds: an empty one is the system's to give. */
  function keep(name: string, records: dns.RecordWithTtl[], family: 4 | 6): Promise<Address[]> | Address[] {
    if (records.length === 0) return system(name);
    const ttl = Math.min(maxTtl, Math.max(minTtl, Math.min(...records.map((record) => record.ttl))));
    const addresses = records.map((record) => ({ address: record.address, family }));
    if (kept.size >= keptAnswers) {
      for (const [held, answer] of kept) if (answer.expires <= now()) kept.delete(held);
    }
    kept.set(name, { addresses, expires: now() + ttl * 1000 });
    return addresses;
  }

  async function resolve(hostname: string): Promise<Address[]> {
    const family = net.isIP(hostname);
    if (family === 4 || family === 6) return [{ address: hostname, family }];

    const name = hostname.toLowerCase().replace(/\.$/, "");
    if (systemsOwn(name) || (await hostsFile()).has(name)) return system(hostname);

    const answer = kept.get(name);
    if (answer && answer.expires > now()) return answer.addresses;

    let asked = asking.get(name);
    if (!asked) {
      asked = ask(name).finally(() => asking.delete(name));
      asking.set(name, asked);
    }
    return asked;
  }

  const lookup: net.LookupFunction = (hostname, options, callback) => {
    const family = familyOf(options.family);
    resolve(hostname).then(
      (addresses) => {
        const fitting = family === 0 ? addresses : addresses.filter((address) => address.family === family);
        const [first] = fitting;
        if (!first) {
          // A family the DNS servers' answer lacks, as the AAAA of a name kept for its A records.
          dns.lookup(hostname, options, callback);
        } else if (options.all) {
          callback(null, fitting);
        } else {
          callback(null, first.address, first.family);
        }
      },
      (error: NodeJS.ErrnoException) => callback(error, options.all ? [] : ""),
    );
  };

  return { resolve, lookup };
}

/** Whether a name is the system's to answer whatever the DNS servers say. */
function systemsOwn(name: string): boolean {
  return !name.includes(".") || name === "localhost" || name.endsWith(".localhost") || name.endsWith(".local");
}

/** The code of a DNS error: `dns.NODATA` and the others; "" for an error without one. */
function codeOf(error: unknown): string {
  const code = (error as { code?: unknown } | null)?.code;
  return typeof code === "string" ? code : "";
}

/** The family a lookup asks for: 0 = either. */
function familyOf(family: number | string | undefined): 0 | 4 | 6 {
  if (family === 4 || family === "IPv4") return 4;
  if (family === 6 || family === "IPv6") return 6;
  return 0;
}

async function systemLookup(hostname: string): Promise<Address[]> {
  const found = await dns.promises.lookup(hostname, { all: true });
  return found.map(({ address, family }) => ({ address, family: family === 6 ? 6 : 4 }));
}

/** The names of the hosts file; none when it cannot be read. */
async function namesOfHostsFile(): Promise<Set<string>> {
  const path =
    process.platform === "win32" ? `${process.env.SystemRoot ?? "C:\\Windows"}\\System32\\drivers\\etc\\hosts` : "/etc/hosts";
  const names = new Set<string>();
  try {
    for (const line of (await readFile(path, "utf8")).split("\n")) {
      const [, ...named] = line.replace(/#.*/, "").trim().split(/\s+/);
      for (const name of named) names.add(name.toLowerCase().replace(/\.$/, ""));
    }
  } catch {
    // No hosts file: every name goes to the DNS servers first.
  }
  return names;
}

/** What `read` gives, read again once it is `ms` old, and once for all who ask meanwhile. */
function keptFor<T>(ms: number, read: () => Promise<T>, now: () => number): () => Promise<T> {
  let held: { value: Promise<T>; at: number } | undefined;
  return () => {
    if (!held || now() - held.at >= ms) held = { value: read(), at: now() };
    return held.value;
  };
}

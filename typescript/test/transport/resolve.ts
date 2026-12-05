// The checks of how the package's fetch on Node finds a name's addresses (src/transport/resolve.ts):
// against a stand-in of the DNS servers that counts what it is asked, and a stand-in of Node's
// own lookup, both given to the lookup the checks make, and once against the real ones.
import assert from "node:assert/strict";
import type * as dns from "node:dns";
import { createLookup, type Address, type LookupParts, type Resolver } from "../../dist/transport/resolve.js";
import { check } from "../checks.ts";

/** What the DNS stand-in answers a name with: its A or AAAA records, or the error of its code. */
type Answer = dns.RecordWithTtl[] | string;

/**
 * A lookup over stand-ins: `asked` is what the DNS servers were asked, `system` what Node's lookup
 * was, and `made` how many resolvers were made.
 */
function standIns(answers: { a?: Answer; aaaa?: Answer } = {}, hosts: string[] = []) {
  const asked: string[] = [];
  const system: string[] = [];
  let made = 0;
  let now = 1_000_000;
  const answered = async (kind: string, hostname: string, answer: Answer | undefined): Promise<dns.RecordWithTtl[]> => {
    asked.push(`${kind} ${hostname}`);
    await new Promise((resolve) => setTimeout(resolve, 5));
    if (answer === undefined || typeof answer === "string") {
      throw Object.assign(new Error(`${kind} ${hostname}`), { code: answer ?? "ENODATA" });
    }
    return answer;
  };
  const resolver: Resolver = {
    resolve4: (hostname) => answered("A", hostname, answers.a),
    resolve6: (hostname) => answered("AAAA", hostname, answers.aaaa),
  };
  const parts: LookupParts = {
    resolver: () => {
      made++;
      return resolver;
    },
    system: async (hostname): Promise<Address[]> => {
      system.push(hostname);
      return [{ address: "192.0.2.99", family: 4 }];
    },
    hostsFile: async () => new Set(hosts),
    now: () => now,
  };
  return { lookup: createLookup(parts), asked, system, made: () => made, later: (seconds: number) => (now += seconds * 1000) };
}

const a = (address: string, ttl: number): dns.RecordWithTtl => ({ address, ttl });

check("transport: lookups of one name at once ask the DNS servers once, and its answer is kept for its TTL", async () => {
  const { lookup, asked, later } = standIns({ a: [a("192.0.2.1", 60), a("192.0.2.2", 120)] });
  const found = await Promise.all(Array.from({ length: 100 }, () => lookup.resolve("api.example.test")));

  for (const addresses of found) {
    assert.deepStrictEqual(addresses, [
      { address: "192.0.2.1", family: 4 },
      { address: "192.0.2.2", family: 4 },
    ]);
  }
  assert.deepStrictEqual(asked, ["A api.example.test"]);

  later(59);
  await lookup.resolve("API.example.test.");
  assert.equal(asked.length, 1, "asked again within the TTL, or by another spelling of the name");
  later(1);
  await lookup.resolve("api.example.test");
  assert.equal(asked.length, 2, "kept past the shortest TTL of its records");
});

check("transport: an answer is kept for 10 s at least and 300 s at most, whatever its TTL", async () => {
  const short = standIns({ a: [a("192.0.2.1", 0)] });
  await short.lookup.resolve("short.example.test");
  short.later(9);
  await short.lookup.resolve("short.example.test");
  assert.equal(short.asked.length, 1);

  const long = standIns({ a: [a("192.0.2.1", 86_400)] });
  await long.lookup.resolve("long.example.test");
  long.later(300);
  await long.lookup.resolve("long.example.test");
  assert.equal(long.asked.length, 2);
});

check("transport: a name with no A records is asked for its AAAA records", async () => {
  const { lookup, asked, system } = standIns({ a: "ENODATA", aaaa: [a("2001:db8::1", 60)] });
  assert.deepStrictEqual(await lookup.resolve("six.example.test"), [{ address: "2001:db8::1", family: 6 }]);
  assert.deepStrictEqual(asked, ["A six.example.test", "AAAA six.example.test"]);
  assert.deepStrictEqual(system, []);
});

check("transport: a name the DNS servers fail to answer is Node's lookup's", async () => {
  for (const code of ["ENOTFOUND", "ETIMEOUT", "ESERVFAIL", "ECONNREFUSED"]) {
    const { lookup, system } = standIns({ a: code });
    assert.deepStrictEqual(await lookup.resolve("failed.example.test"), [{ address: "192.0.2.99", family: 4 }], code);
    assert.deepStrictEqual(system, ["failed.example.test"], code);
  }
  const neither = standIns({ a: "ENODATA", aaaa: "ENODATA" });
  await neither.lookup.resolve("none.example.test");
  assert.deepStrictEqual(neither.system, ["none.example.test"]);
});

check("transport: after the DNS servers fail otherwise than by an answer, the next name is asked of a resolver made again", async () => {
  for (const code of ["ETIMEOUT", "ECONNREFUSED", "ESERVFAIL"]) {
    const { lookup, made } = standIns({ a: code });
    await lookup.resolve("one.example.test");
    await lookup.resolve("two.example.test");
    assert.equal(made(), 2, code);
  }
  // A server that said the name has no such records, or does not exist, answered: its resolver stays.
  for (const answers of [{ a: "ENOTFOUND" }, { a: "ENODATA", aaaa: "ENODATA" }]) {
    const { lookup, made } = standIns(answers);
    await lookup.resolve("one.example.test");
    await lookup.resolve("two.example.test");
    assert.equal(made(), 1, JSON.stringify(answers));
  }
});

check("transport: an IP literal is its own address, and names the system may answer otherwise are Node's lookup's", async () => {
  const { lookup, asked, system } = standIns({ a: [a("192.0.2.1", 60)] }, ["pinned.example.test"]);
  assert.deepStrictEqual(await lookup.resolve("192.0.2.7"), [{ address: "192.0.2.7", family: 4 }]);
  assert.deepStrictEqual(await lookup.resolve("::1"), [{ address: "::1", family: 6 }]);

  const own = ["localhost", "app.localhost", "printer.local", "intranet", "pinned.example.test", "Pinned.Example.Test."];
  for (const name of own) await lookup.resolve(name);
  assert.deepStrictEqual(asked, []);
  assert.deepStrictEqual(system, own);
});

check("transport: the lookup answers as net.connect asks, one address or all", async () => {
  const { lookup } = standIns({ a: [a("192.0.2.1", 60), a("192.0.2.2", 60)] });
  const one = await new Promise<[string, number | undefined]>((resolve, reject) =>
    lookup.lookup("api.example.test", {}, (error, address, family) => (error ? reject(error) : resolve([address as string, family]))),
  );
  const all = await new Promise<unknown>((resolve, reject) =>
    lookup.lookup("api.example.test", { all: true }, (error, addresses) => (error ? reject(error) : resolve(addresses))),
  );

  assert.deepStrictEqual(one, ["192.0.2.1", 4]);
  assert.deepStrictEqual(all, [
    { address: "192.0.2.1", family: 4 },
    { address: "192.0.2.2", family: 4 },
  ]);
});

check("transport: the real lookup finds localhost", async () => {
  const addresses = await createLookup().resolve("localhost");
  assert.ok(
    addresses.some(({ address }) => address === "127.0.0.1" || address === "::1"),
    `localhost is ${JSON.stringify(addresses)}`,
  );
});

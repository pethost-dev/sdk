// The checks that the package's fetch on Node holds a process up only while a call is open: a
// program that made a call over it, and kept the session for the next one, exits once it is done.
import assert from "node:assert/strict";
import { spawn } from "node:child_process";
import { mkdtempSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { check } from "../checks.ts";
import { answer, certificate, standIn } from "./harness.ts";

/** The longest a program may take to exit once it printed its answer, in milliseconds. */
const exitMs = 1000;

check("transport: a program exits once its call over the shared session is done", async () => {
  const server = await standIn((stream) => answer(stream, "done"));
  const scratch = mkdtempSync(join(tmpdir(), "pethost-sdk-exit-"));
  try {
    const trusted = join(scratch, "certificate.pem");
    writeFileSync(trusted, certificate);
    const program = new URL("program.ts", import.meta.url).pathname;
    const child = spawn(process.execPath, ["--experimental-strip-types", "--no-warnings", program, server.url], {
      env: { ...process.env, NODE_EXTRA_CA_CERTS: trusted },
      stdio: ["ignore", "pipe", "pipe"],
    });

    let printed = "";
    let errors = "";
    let answeredAt = 0;
    child.stdout.on("data", (chunk: Buffer) => {
      printed += String(chunk);
      if (printed.includes("\n") && answeredAt === 0) answeredAt = performance.now();
    });
    child.stderr.on("data", (chunk: Buffer) => (errors += String(chunk)));
    const killer = setTimeout(() => child.kill(), 30_000);
    const code = await new Promise<number | null>((resolve) => child.once("exit", resolve));
    clearTimeout(killer);
    const exitedAfter = performance.now() - answeredAt;

    assert.equal(code, 0, `the program failed: ${errors}`);
    assert.equal(printed, "done\n");
    assert.ok(exitedAfter < exitMs, `the program exited ${Math.round(exitedAfter)} ms after its answer`);
    assert.equal(server.connections, 1);
  } finally {
    rmSync(scratch, { recursive: true, force: true });
    await server.close();
  }
});

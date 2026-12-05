// The program exit.ts runs: one call over the package's fetch on Node, to the URL it is given,
// whose answer it prints. It closes nothing: the process must exit by itself.
import * as network from "#transport";

const answered = await network.fetch!(process.argv[2]!, { method: "POST" });
process.stdout.write(`${await answered.text()}\n`);

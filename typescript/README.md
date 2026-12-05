# Pethost SDK for TypeScript and JavaScript

[Pethost](https://pethost.dev) is the agent-first cloud for everything you build: your agent
deploys and debugs your apps, and you see all of it in a simple panel. One flat price covers
as many Docker Compose projects as fit in your plan. This package is its API as a typed
client for Node 22, Bun and Deno. It reads the machine, deploys a project, queries its logs and
requests or follows them as they come, and runs commands in its containers: the calls an agent
makes, and the API's streams.

It is also the client of [Pethost Agent Sandboxes](https://pethost.dev/sandboxes/),
Firecracker microVMs for AI agents, under `pethost/sandboxes`: its section below says how.

## Install

```sh
npm install pethost          # Node 22 or newer; Bun: bun add pethost
deno add jsr:@pethost/sdk    # Deno, from JSR: import from "@pethost/sdk"
```

`Sandboxes` is imported from `pethost/sandboxes`, on JSR from `@pethost/sdk/sandboxes`.

## Get a token

In [the panel](https://console.pethost.dev), open Settings and make a token under "API
tokens". It starts with `pth_` and acts as your account, so keep it out of the code: the
program below reads it from the environment, as `PETHOST_TOKEN`.

## Workspaces

Each plan the account buys is a workspace: one machine of the plan's size, with its projects. A
request's `workspace` names one, by its id or its name; a client made with `new Pethost({ token,
workspace: "..." })` sends that in every request that names none. With neither, a call goes to the
account's only workspace, and is refused, with the workspaces in the error, when the account has
several.

## A first program

It reads the machine and its projects, then deploys to the project `notes` by writing one
file, `/hello.txt`.

```ts
import { Pethost, PethostError } from "pethost";

const pethost = new Pethost({ token: process.env.PETHOST_TOKEN! });

// The machine, and every project on it.
const { machine, projects } = await pethost.getMachine();
console.log(machine?.hostname);
for (const project of projects) console.log(project.projectId);

// A deploy to the project "notes": one file written, the others as they are. The call waits a
// while for the deploy to end: the operation's status says whether it did.
try {
  const { operation, project, violations } = await pethost.deployProject({
    projectId: "notes",
    files: [{ path: "/hello.txt", text: "Hello from the Pethost SDK\n" }],
  });
  for (const violation of violations) console.log(`${violation.location}: ${violation.violationMessage}`);
  if (operation) console.log(operation.status);
  if (project) console.log(project.url);
} catch (error) {
  if (!(error instanceof PethostError)) throw error;
  if (error.projectBusy) console.log(`busy with ${error.projectBusy.operationId}: try again when it ends`);
  else console.log(`${error.code}: ${error.message}`);
}
```

## Methods

A method is one call of the API. It takes the call's request and answers with its response,
both described in [the API's reference](https://pethost.dev/docs/api/) and in the comments an
editor shows. A stream answers with its responses one by one, as "Streams" below shows.

| Method | What it does | Effect |
|---|---|---|
| `listWorkspaces` | List workspaces | Reads only |
| `getMachine` | Get the machine | Reads only |
| `runMachineAction` | Run a machine action | Destructive |
| `getProject` | Get a project | Reads only |
| `createProject` | Create a project |  |
| `deployProject` | Deploy a project | Destructive |
| `moveProject` | Move a project to another workspace | Destructive |
| `listCommits` | List a project's commits | Reads only |
| `runProjectAction` | Run a project action | Destructive |
| `setProjectAlerts` | Set a project's alerts | Destructive |
| `getOperation` | Get an operation | Reads only |
| `queryHttpTraffic` | Query HTTP traffic | Reads only |
| `queryContainerLogs` | Query container logs | Reads only |
| `createDatabase` | Create a database |  |
| `linkDatabase` | Link projects to a database | Destructive |
| `runServiceCommand` | Run a command in a service | Destructive |
| `readPath` | Read a file or directory | Reads only |
| `createTransfer` | Upload or download a file | Destructive |
| `watchOperation` | Watch an operation | Stream |
| `tailContainerLogs` | Follow container logs | Stream |
| `tailHttpTraffic` | Follow HTTP traffic | Stream |

- A key left out of a request, or `undefined`, is not sent.
- Where the API takes one of several fields, the request takes one of several keys, and two
  do not compile. A response says which one it holds.
- A time is a `Date` and a 64-bit number a `bigint`.
- A value of an enum is its name as a string. A value newer than your version of the SDK
  arrives as its number.
- Nothing retries, pages or waits on its own. To cancel a call or limit its time, pass
  `{ signal }` as the second argument.

## Streams

A stream is a method that returns what to loop over with `for await`: each response as the API
sends it, for as long as the loop runs. This program prints a project's newest log lines, then
follows them.

```ts
import { Pethost } from "pethost";

const pethost = new Pethost({ token: process.env.PETHOST_TOKEN! });

// The newest lines of the project "notes", and where a stream goes on from them without
// missing one.
const newest = await pethost.queryContainerLogs({ projectId: "notes" });
for (const line of newest.lines) console.log(line.service, line.text);

// Each later line as it is written. The loop ends when the stream fails; to stop it sooner,
// leave the loop or abort a signal given as `{ signal }`.
const request = { projectId: "notes", afterCursor: newest.tailCursor };
for await (const { line } of pethost.tailContainerLogs(request)) {
  if (line) console.log(line.service, line.text);
}
```

The call is made when the loop starts. A stream that fails throws a `PethostError` from the
loop, once, after the responses that came before it. Leaving the loop, or aborting the signal,
ends the call. The package does not call again by itself: where a response carries a cursor,
as a log line does, a new call goes on from it.

## JSON

Every message has a constant of its name that writes it as the API's own JSON and reads it
back: what the API answers and takes over HTTP, and what
[its reference](https://pethost.dev/docs/api/) documents. This program prints the machine
that way.

```ts
import { GetMachineResponse, Pethost } from "pethost";

const pethost = new Pethost({ token: process.env.PETHOST_TOKEN! });

// The machine and its projects as the API's own JSON: `apps_domain`, not `appsDomain`.
const json = GetMachineResponse.toJson(await pethost.getMachine());
const text = JSON.stringify(json, null, 2);
console.log(text);

// And back: the message again, typed as the call answered it.
const { machine } = GetMachineResponse.fromJson(JSON.parse(text));
console.log(machine?.appsDomain);
```

- The JSON has the API's names, not this package's: a field as `project_id`, a value of an
  enum with its prefix, a 64-bit number as a string, a time as RFC 3339.
- `JSON.stringify` of a message is not the API's JSON: use `toJson` first.
- `toJson` writes a message as a call sends it: no key for a zero that the API reads as
  absent, and a time to the millisecond. In those two ways a response written back may differ
  from what the API wrote.
- `fromJson` throws on a field the API does not have, as the API refuses one, and on a name of
  an enum's value newer than your version of the SDK.

## Errors

A call that fails rejects with a `PethostError`:

- `error.code` says how it failed, to branch on:
  `CANCELLED`, `UNKNOWN`, `INVALID_ARGUMENT`, `DEADLINE_EXCEEDED`, `NOT_FOUND`, `ALREADY_EXISTS`, `PERMISSION_DENIED`, `RESOURCE_EXHAUSTED`, `FAILED_PRECONDITION`, `ABORTED`, `OUT_OF_RANGE`, `UNIMPLEMENTED`, `INTERNAL`, `UNAVAILABLE`, `DATA_LOSS`, `UNAUTHENTICATED`.
  A server that could not be reached is `UNAVAILABLE`, and a call you aborted is `CANCELLED`.
- `error.message` is the server's sentence for people.
- A detail, when the server sent one, says what to do next:
  - `error.projectBusy`: Detail of an UNAVAILABLE error: an operation, or a short action, holds the project. The message says the same in words.
  - `error.projectChanged`: Detail of an ABORTED error: baseDeployId is not the current deploy: the project was deployed since you read it. Read it again (Project.deployId) and redo your change on its files.
  - `error.machineUnreachable`: Detail of an UNAVAILABLE error: the machine does not answer now, as while it restarts. Call again later.
  - `error.databaseLinkRefusal`: Detail of a FAILED_PRECONDITION error from linkDatabase or createDatabase: a project of `link` cannot be linked to the database. Nothing changed.
  - `error.databaseSizeRefusal`: Detail of a FAILED_PRECONDITION error from RunProjectActionRequest.setDatabaseSize: the database cannot take that size now. Nothing changed.
  - `error.noMachine`: Detail of a FAILED_PRECONDITION error: there is no machine to run projects on yet, since the caller has no workspace, or the workspace's machine is being prepared.
  - `error.paymentOverdue`: Detail of a FAILED_PRECONDITION error: the workspace's last payment failed, and it stayed unpaid past the day its projects were to stop. Its machine is suspended, with every project on it stopped, and every call on the workspace is refused until it is paid, which its owner does in the workspace's settings in the panel. Still unpaid at endTime, it ends: its machine is deleted with every project on it, and its backups are kept for 30 days.
  - `error.workspaceChoice`: Detail of an error that needs `workspace`: FAILED_PRECONDITION when the call named none and the caller has several, INVALID_ARGUMENT when it named none of theirs. Name one of these, by what the person asked for: a project that exists is in those of holdingProject; for something new, ask the person, showing each one's size and what is free.
  - `error.workspaceNotGranted`: Detail of a PERMISSION_DENIED error: the account has the workspace `workspace` named (or the connection is pinned to), but the person has not let this token reach it; or the call named none and the token reaches none of the account's workspaces.
  - `error.projectMoved`: Detail of a FAILED_PRECONDITION error: the project moved to another workspace (moveProject). Call there, naming it as `workspace`; ids of operations and snapshots from before stay behind.

## Connections

On Node, a client calls over HTTP/2, and every client of the process shares its connections: one to
each of Pethost's servers, however many calls are open at once, its address looked up without
waiting on Node's thread pool. A connection with no call open does not keep the process running.
Node's own `fetch` makes the call instead for a server that answers only HTTP/1.1, for a body
larger than 256 KiB or given as a stream, which it sends on a connection of its own, and for every
call while `globalThis.fetch` is replaced, an environment variable names a proxy, or a dispatcher
of undici's other than its plain `Agent` is the global one. In a browser, a worker, Deno and Bun, a
client calls the runtime's own `fetch`. Everywhere, a `fetch` given in the client's options is the
one it calls.

## Pethost Agent Sandboxes

[Pethost Agent Sandboxes](https://pethost.dev/sandboxes/) are Firecracker microVMs for AI agents,
each with its own kernel and root inside. A sandbox starts in about 0.15 s, pauses with its memory
and processes while the agent thinks, and wakes in 0.1 s at the next call. Its client is in this
package too: `Sandboxes`, from `pethost/sandboxes`, or on JSR from `@pethost/sdk/sandboxes`.
It takes the same API token. A workspace of sandboxes is a workspace of its own: a request's
`workspace`, or the client's, names it, as with `Pethost`.

This program creates a sandbox from the template `base`, writes a file into it, runs it, asks a
coding agent in it for a test, and pauses it:

```ts
import { Sandboxes } from "pethost/sandboxes";

const sandboxes = new Sandboxes({ token: process.env.PETHOST_TOKEN! });
const { sandboxId } = await sandboxes.createSandbox({ template: "base" });
await sandboxes.writeFiles({ sandboxId, changes: [{ path: "hello.py", text: "print(6 * 7)" }] });
const command = await sandboxes.runCommand({ sandboxId, command: "python3 hello.py" });
console.log(command.exitCode, command.stdout); // 0 "42\n"
const turn = await sandboxes.promptAgent({ sandboxId, prompt: "Add a test for hello.py" });
console.log(turn.state, turn.reply);
await sandboxes.pauseSandbox({ sandboxId });
```

The calls into a sandbox (commands, files, the desktop, links, coding agents) go to the server it
runs on, not to the API. The client asks the API for a connection to that server by itself
(`connectSandbox`), or takes the one `createSandbox` answers with, keeps it
per sandbox until 60 s before it expires, and asks for a new one, once, when the server
refuses it: a token that expired or was revoked, or a sandbox that moved to another server. You
write no URL and no token, and your API token never goes to a sandbox's server. A request with a
`requestId` that you leave out gets one of its own for each call:
`createSandbox`, `createTemplate`, `runCommand`, `promptAgent`.
A call made again at a new connection keeps it, so the server does it once.

| Method | What it does | Effect |
|---|---|---|
| `getWorkspace` | Read the workspace | Reads only |
| `setSshKeys` | Set the SSH keys |  |
| `setSecret` | Set a secret |  |
| `deleteSecret` | Delete a secret |  |
| `createSandbox` | Create a sandbox |  |
| `getSandbox` | Read a sandbox | Reads only |
| `listSandboxes` | List sandboxes | Reads only |
| `updateSandbox` | Change a sandbox's settings | Destructive |
| `pauseSandbox` | Pause a sandbox |  |
| `stopSandbox` | Stop a sandbox | Destructive |
| `resumeSandbox` | Resume a sandbox |  |
| `deleteSandbox` | Delete a sandbox | Destructive |
| `connectSandbox` | Get a sandbox's address and root token |  |
| `getSandboxMetrics` | Read a sandbox's metrics | Reads only |
| `listSandboxEvents` | List a sandbox's events | Reads only |
| `watchSandboxEvents` | Follow a sandbox's events | Stream |
| `createTemplate` | Save a template |  |
| `getTemplate` | Read a template version | Reads only |
| `listTemplates` | List templates | Reads only |
| `deleteTemplate` | Delete a template |  |
| `listUsage` | List usage | Reads only |
| `runCommand` | Run a command | Destructive |
| `getCommand` | Wait for a command | Reads only |
| `stopCommand` | Stop a command | Destructive |
| `listCommands` | List running commands | Reads only |
| `watchCommand` | Follow a command's output | Stream |
| `readFile` | Read a file | Reads only |
| `listFiles` | List files | Reads only |
| `writeFiles` | Write files | Destructive |
| `watchFiles` | Follow file changes | Stream |
| `controlDesktop` | Use the desktop | Destructive |
| `createLink` | Make a link |  |
| `promptAgent` | Prompt a coding agent | Destructive |
| `getAgentTurn` | Wait for an agent's turn | Reads only |
| `stopAgentTurn` | Stop an agent's turn |  |
| `listConversations` | List agent conversations | Reads only |
| `watchConversation` | Follow an agent conversation | Stream |

A call that fails rejects with a `SandboxesError`: `code` and `message` as `PethostError` has
them, and a detail, when the server sent one:

- `error.limitReached`: RESOURCE_EXHAUSTED: a limit of the workspace.
- `error.stopped`: FAILED_PRECONDITION from a call into a sandbox, an SSH login or a request to a port while it is STOPPED and its lifecycle does not wake it (Lifecycle.wakeWhenStopped): resumeSandbox starts it.
- `error.usageUnpaid`: FAILED_PRECONDITION: nothing pays for the workspace's usage now (Billing.suspended), so the call starts, resumes or wakes no sandbox, and makes no template: its owner adds to the balance, or starts the plan if it is in its trial, in the workspace's settings.
- `error.restoring`: UNAVAILABLE from a call into a sandbox, an SSH login or a request to a port while its disk is fetched from object storage for its start (Sandbox.restore): try again in a while.
- `error.noCapacity`: UNAVAILABLE: no room for it now.
- `error.nameTaken`: ALREADY_EXISTS: a sandbox of the workspace that is not DELETED has the name.
- `error.workspaceChoice`: FAILED_PRECONDITION: the call must name its `workspace`.
- `error.agentSignIn`: FAILED_PRECONDITION from promptAgent: the agent cannot reach its model.

[Agent Sandboxes' API reference](https://pethost.dev/docs/sandboxes/api/) has every call, message
and field.

## Links

- [The API's reference](https://pethost.dev/docs/api/): every call, message and field.
- [The panel](https://console.pethost.dev): your machine, your projects and your API tokens.
- [pethost.dev](https://pethost.dev): what Pethost is.

## App Platform: Docker Compose hosting at one flat price

Pethost has two products, sold apart. The App Platform is managed hosting for Docker Compose
projects. A plan has a set size in CPU, memory and disk, at one flat price, for as many projects
as fit. Pethost's software deploys them, gives them HTTPS addresses, keeps their request logs and
backs them up every night. You run it through your agent or from a web panel: both show the same
projects, logs and requests.

- **Always on:** no cold starts, nothing sleeps, on every plan. Security updates install
  themselves.
- **HTTPS addresses:** anything.yourname.pethost.app at once, or your own domain with one DNS
  record. Certificates renew themselves. A password page in front of the whole site: one
  sentence to your agent.
- **Deploys from GitHub:** every push deploys itself, and an earlier commit is one step back.
- **Request logs:** every request with its status and time, the busiest paths and the error
  rate, kept for 30 days.
- **Nightly backups:** encrypted, stored off the machine, kept for 14 days.
- **SSH and SFTP** into any container, and a terminal in the panel.
- **Docker Compose, as written:** a project is a Compose file, and the same file runs anywhere
  else Docker does. A database is one click, Postgres, MariaDB or Valkey, with a page for
  connecting your apps, at no extra cost.
- **In the EU:** your data lives on your machine, and requests to your sites go straight to
  it, never through our panel.

**Pricing.** Starter is €9.99 a month for 2 vCPU, 3 GB of memory and 30 GB of SSD. Grow is
€17.99 for 4 vCPU, 6 GB and 60 GB. Scale is €59.99 for 8 vCPU, 30 GB and 200 GB. Prices are without
VAT. Whatever the plan, you can try anything: as many projects, containers and databases as
fit, nothing metered, and nothing billed on top. The App Platform has no free tier.
[See the plans](https://pethost.dev/#pricing).

**Who it is for.** Solo developers and early startups who host several projects, bots or small
apps and want one fixed monthly bill, and people who build with an AI agent and want it to
deploy and run what it wrote. It is not for large teams whose applications need several regions
or autoscaling: a plan's size is the limit.

## Agent Sandboxes: cloud VMs for AI agents, paused while they think

Pethost Agent Sandboxes are Firecracker microVMs for AI agents, each with its own kernel and root
inside. A sandbox starts in about 0.15 s, pauses with its memory and processes while the agent
thinks, and wakes in 0.1 s at the next call. Commands, files, SSH, a desktop with Chrome, Claude
Code and Codex installed, templates, an egress allow-list and API keys the sandbox never
holds. In the EU.

- **A VM per sandbox:** every sandbox is its own Firecracker microVM with its own Linux kernel,
  root inside.
- **Billed by the second** at its size's price: 2 vCPU, 4 GiB and 10 GiB for $0.018 an hour;
  each run rounded up to a second, 10 s at least.
- **Paused while idle:** it keeps its memory and processes at 30% of the running price, and the
  next call wakes it in about 0.1 s, exactly where it was. Idle longer, it stops: its disk goes to
  object storage at $0.03 per GiB a month of its own data. Nothing is deleted unless a timer says
  so.
- **Starts are free and unlimited:** creating and starting a stopped sandbox cost nothing, and no
  plan counts them; one limit against abuse, 300 a minute, is the same for every workspace.
- **API keys never enter a sandbox:** it sees a placeholder, and the egress proxy puts the key in
  HTTPS request headers, only to the hosts named. An egress allow-list by domain, wildcard, IP or
  CIDR; DNS answers only allowed names.

**Pricing.** Plans from $20 a month without VAT, the price being usage it includes; a balance
pays past it. A free trial: 7 days with $1 of usage. [See Agent Sandboxes](https://pethost.dev/sandboxes/).

**Who it is for.** Companies and developers who build on agents: AI products that run the code
their model writes, coding-agent tools, RL and eval teams, people who run Claude Code or Codex in
the cloud.

## How the App Platform compares

| If you use | The difference |
|---|---|
| [Heroku](https://pethost.dev/about/#heroku), [Render](https://pethost.dev/about/#render), [DigitalOcean App Platform](https://pethost.dev/about/#digitalocean) | There each app, worker and database is one more line on the bill. On Pethost one flat price covers everything you run: as many projects and databases as fit, and nothing sleeps. |
| [Railway, Fly.io](https://pethost.dev/about/#railway), [Koyeb](https://pethost.dev/about/#koyeb) | There CPU, memory and traffic are metered, so the bill moves with every busy month. On Pethost your plan's size is the limit: nothing is metered, nothing is billed on top. |
| [Vercel, Netlify](https://pethost.dev/about/#vercel) | Made for front ends and serverless functions: a bot, a long-running worker or a database is another service with its own price. Pethost runs the front end, the back end and the database side by side, at one flat price. |
| [Coolify, Dokploy](https://pethost.dev/about/#coolify), [CapRover, Dokku, Easypanel](https://pethost.dev/about/#caprover) | Self-hosted: the server is yours to rent, update, secure and back up. On Pethost the server and the panel come together, both looked after for you, and agents are first-class users, not an add-on. |
| [Sliplane](https://pethost.dev/about/#sliplane) | The closest: a flat price per server. There a Compose file is converted into its own services; Pethost runs a Compose project as written. |
| [Replit](https://pethost.dev/about/#replit) | You build and publish inside Replit, with its own agent. Pethost works with the agent you already use, and one flat price covers all your apps. |
| [PythonAnywhere](https://pethost.dev/about/#pythonanywhere) | Python only, no Docker. Pethost runs anything Docker runs, in any language. |
| [A VPS you set up yourself](https://pethost.dev/about/#vps) | The server is the cheap part. You still set up the proxy, DNS, certificates, backups and updates yourself, and fix them when they break. On Pethost all of that is done. |

[About Pethost](https://pethost.dev/about/) has each comparison in full, with prices.

## Questions

**Which AI agents does Pethost work with?**
Almost any agent that supports skills and MCP. The ones we tested ourselves: Claude Code, Codex,
Cursor, ChatGPT, Gemini CLI, OpenClaw, Hermes and Pi.

**What can I deploy?**
Anything that runs in Docker: web apps, APIs, bots, workers, databases. No Dockerfile? With the
plugin installed, your agent knows the details and writes it for you.

**Do I need an agent?**
No. The web panel does the same, and shows the same projects, logs and requests.

**Can I use my own domain?**
Yes. One DNS record, and the certificate comes by itself.

**Is there a free tier?**
No: App Platform plans start at €9.99 a month, and nothing sleeps. Agent Sandboxes has a free
trial of 7 days with $1 of usage. Cancel any time:
[refunds and cancellation](https://pethost.dev/refunds/) has the rules.


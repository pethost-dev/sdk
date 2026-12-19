"""The asyncio client. Generated from v1/panel.proto by the template that also writes
_client.py: do not edit."""

from __future__ import annotations

import asyncio
from collections.abc import AsyncGenerator, AsyncIterator, Awaitable, Callable, Sequence
from datetime import datetime
from typing import TypeVar, overload

from connectrpc.errors import ConnectError as _ConnectError

import pethost._convert as _convert
import pethost._runtime as _rt
from pethost._types import (
    ArchiveUpload,
    BackUpAction,
    CancelOperationAction,
    ContainerLogFilter,
    CreateDatabaseResponse,
    CreateProjectResponse,
    CreateTransferResponse,
    DatabaseDump,
    DatabaseEngine,
    DatabaseLinkRequest,
    DatabaseSwitch,
    DeleteProjectAction,
    DeployProjectResponse,
    FileChange,
    FileUpload,
    GetMachineResponse,
    GetOperationResponse,
    GetProjectResponse,
    HttpTrafficFilter,
    LinkDatabaseResponse,
    ListCommitsResponse,
    ListWorkspacesResponse,
    MountVolume,
    MoveProjectResponse,
    PathDownload,
    ProjectExtension,
    ProjectMetadata,
    ProjectSource,
    QueryContainerLogsResponse,
    QueryHttpTrafficResponse,
    ReadPathResponse,
    RecreateServiceAction,
    RestartMachineAction,
    RestoreSnapshotAction,
    RunMachineActionResponse,
    RunProjectActionResponse,
    RunServiceCommandResponse,
    ServicesAction,
    SetDatabaseSizeAction,
    SetProjectAlertsResponse,
    SiteCheck,
    SshKey,
    TailContainerLogsResponse,
    TailHttpTrafficResponse,
    TrafficRule,
    WatchOperationResponse,
)
from pethost._wire.v1.panel_connect import PanelServiceClient as _Wire

_Request = TypeVar("_Request")
_Response = TypeVar("_Response")
_Self = TypeVar("_Self", bound="AsyncPethost")


class AsyncPethost:
    """Pethost's API for asyncio: `Pethost`'s methods, each awaited, and its streams, each read
    with `async for`.

        async with AsyncPethost() as pethost:
            print(await pethost.list_workspaces("..."))
    """

    def __init__(
        self,
        token: str | None = None,
        *,
        base_url: str = "https://console.pethost.dev",
        timeout: float | None = 60.0,
        workspace: str = "",
    ) -> None:
        """
        Args:
            token: The API token, "pth_...": a person makes one in the panel's Settings, under "API tokens". None = the environment's PETHOST_TOKEN.
            base_url: The API's address.
            timeout: Seconds one call may take, the API's own waiting included: a call that waits for an operation or runs a command can be told to take longer than this. None = no limit. A stream has no limit: it lasts as long as its loop.
            workspace: The workspace of every call whose request names none: its id or name (list_workspaces). A request's own workspace goes before it. Empty = none: the API then takes the account's only workspace, and refuses a call with WorkspaceChoice when it has several.
        """
        caller = _rt.Caller(_rt.token_or_environment(token))
        self._workspace = workspace
        self._wire = _Wire(base_url, interceptors=[caller], timeout_ms=_rt.timeout_ms(timeout))
        # The wire layer's timeout is a call's whole time, and a call cannot lift its client's:
        # the streams have a client of their own, without one.
        self._streams = _Wire(base_url, interceptors=[caller])

    async def aclose(self) -> None:
        """Closes its connections; `async with` does it."""
        await self._wire.close()
        await self._streams.close()

    async def __aenter__(self: _Self) -> _Self:
        return self

    async def __aexit__(self, *_: object) -> None:
        await self.aclose()

    async def _call(self, method: Callable[[_Request], Awaitable[_Response]], request: _Request) -> _Response:
        try:
            return await method(request)
        except _ConnectError as error:
            raise _convert.error_from_wire(error) from None

    async def _stream(
        self,
        method: Callable[[_Request], AsyncIterator[_rt.Wire]],
        request: _Request,
        read: Callable[[_rt.Wire], _Response],
    ) -> AsyncGenerator[_Response, None]:
        """A stream's responses, each as the API sends it, without its pulses, and its failure
        as the package's error. However it is left, it closes the wire layer's stream, which
        ends the call."""
        wired = method(request)
        try:
            async for response in wired:
                if not _rt.is_pulse(response):
                    yield read(response)
        except _ConnectError as error:
            # The wire layer reports its task's cancelling as a failed call. To asyncio it is
            # none: the task ends cancelled, as with any other await.
            if isinstance(error.__cause__, asyncio.CancelledError):
                raise error.__cause__ from None
            raise _convert.error_from_wire(error) from None
        finally:
            if isinstance(wired, AsyncGenerator):  # It is one, though the wire layer types it an iterator.
                await wired.aclose()

    async def list_workspaces(
        self,
        project_id: str,
        *,
        page_token: str = "",
    ) -> ListWorkspacesResponse:
        """List workspaces.

        The workspaces the caller may reach, by name, 20 a page: each one's id, name, size and what
        is free, location, hostname and apps domain. With project_id, also which of them hold a
        project of that id (holding_project). Free figures and project counts are each machine's
        latest sample, read now: one that did not answer in time leaves them absent (incomplete).
        The one call that takes no `workspace`. A caller that reaches none is refused as a call
        naming no workspace is: NoMachine (no plan) or WorkspaceNotGranted.

        Read-only.

        Args:
            project_id: A project_id: holding_project then says which workspaces have a project of that id.
            page_token: A next_page_token. Empty = the first page.
        """
        return _convert.list_workspaces_response_from_wire(await self._call(self._wire.list_workspaces, _convert.list_workspaces_request(project_id=project_id, page_token=page_token)))

    async def get_machine(
        self,
        *,
        workspace: str = "",
    ) -> GetMachineResponse:
        """Get the machine.

        Start here: the machine (resources, the person's domain, backups, SSH), every project with
        its problems and URL, deleted projects with snapshots, GitHub repositories to create projects
        from, and the workspace it serves. Figures are the latest sample; disk sizes and the day's
        traffic lag a few minutes. Several workspaces and no `workspace`: FailedPreconditionError +
        WorkspaceChoice, which lists them.

        Read-only.

        Args:
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        return _convert.get_machine_response_from_wire(await self._call(self._wire.get_machine, _convert.get_machine_request(workspace=workspace or self._workspace)))

    @overload
    async def run_machine_action(
        self,
        *,
        add_ssh_key: None = None,
        remove_ssh_key_fingerprint: None = None,
        restart_machine: None = None,
        cancel_restart: None = None,
        end_session_id: None = None,
        workspace: str = "",
    ) -> RunMachineActionResponse:
        """Run a machine action.

        One machine action: add or remove the person's SSH public key (for SSH and SFTP to their
        projects' containers: Service.ssh_command), end a session, schedule or cancel a restart.
        Returns the machine.

        Destructive: it may delete or overwrite something.

        At most one of `add_ssh_key`, `remove_ssh_key_fingerprint`, `restart_machine`, `cancel_restart`, `end_session_id`.

        Args:
            add_ssh_key: label: one line, ≤100 chars; empty = the key's comment. An existing key gets the new label.
            remove_ssh_key_fingerprint: A Machine.ssh_keys fingerprint; its sessions end. NotFoundError = no such key.
            restart_machine: Containers come back per restart policy. A new call before the restart replaces it; after (Machine.boot_time changed), restarts again.
            cancel_restart: True = cancels the scheduled restart.
            end_session_id: A Machine.sessions id: ends it now (its key can open new ones until removed). NotFoundError = ended.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        ...

    @overload
    async def run_machine_action(
        self,
        *,
        add_ssh_key: SshKey,
        remove_ssh_key_fingerprint: None = None,
        restart_machine: None = None,
        cancel_restart: None = None,
        end_session_id: None = None,
        workspace: str = "",
    ) -> RunMachineActionResponse:
        """Run a machine action.

        One machine action: add or remove the person's SSH public key (for SSH and SFTP to their
        projects' containers: Service.ssh_command), end a session, schedule or cancel a restart.
        Returns the machine.

        Destructive: it may delete or overwrite something.

        At most one of `add_ssh_key`, `remove_ssh_key_fingerprint`, `restart_machine`, `cancel_restart`, `end_session_id`.

        Args:
            add_ssh_key: label: one line, ≤100 chars; empty = the key's comment. An existing key gets the new label.
            remove_ssh_key_fingerprint: A Machine.ssh_keys fingerprint; its sessions end. NotFoundError = no such key.
            restart_machine: Containers come back per restart policy. A new call before the restart replaces it; after (Machine.boot_time changed), restarts again.
            cancel_restart: True = cancels the scheduled restart.
            end_session_id: A Machine.sessions id: ends it now (its key can open new ones until removed). NotFoundError = ended.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        ...

    @overload
    async def run_machine_action(
        self,
        *,
        add_ssh_key: None = None,
        remove_ssh_key_fingerprint: str,
        restart_machine: None = None,
        cancel_restart: None = None,
        end_session_id: None = None,
        workspace: str = "",
    ) -> RunMachineActionResponse:
        """Run a machine action.

        One machine action: add or remove the person's SSH public key (for SSH and SFTP to their
        projects' containers: Service.ssh_command), end a session, schedule or cancel a restart.
        Returns the machine.

        Destructive: it may delete or overwrite something.

        At most one of `add_ssh_key`, `remove_ssh_key_fingerprint`, `restart_machine`, `cancel_restart`, `end_session_id`.

        Args:
            add_ssh_key: label: one line, ≤100 chars; empty = the key's comment. An existing key gets the new label.
            remove_ssh_key_fingerprint: A Machine.ssh_keys fingerprint; its sessions end. NotFoundError = no such key.
            restart_machine: Containers come back per restart policy. A new call before the restart replaces it; after (Machine.boot_time changed), restarts again.
            cancel_restart: True = cancels the scheduled restart.
            end_session_id: A Machine.sessions id: ends it now (its key can open new ones until removed). NotFoundError = ended.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        ...

    @overload
    async def run_machine_action(
        self,
        *,
        add_ssh_key: None = None,
        remove_ssh_key_fingerprint: None = None,
        restart_machine: RestartMachineAction,
        cancel_restart: None = None,
        end_session_id: None = None,
        workspace: str = "",
    ) -> RunMachineActionResponse:
        """Run a machine action.

        One machine action: add or remove the person's SSH public key (for SSH and SFTP to their
        projects' containers: Service.ssh_command), end a session, schedule or cancel a restart.
        Returns the machine.

        Destructive: it may delete or overwrite something.

        At most one of `add_ssh_key`, `remove_ssh_key_fingerprint`, `restart_machine`, `cancel_restart`, `end_session_id`.

        Args:
            add_ssh_key: label: one line, ≤100 chars; empty = the key's comment. An existing key gets the new label.
            remove_ssh_key_fingerprint: A Machine.ssh_keys fingerprint; its sessions end. NotFoundError = no such key.
            restart_machine: Containers come back per restart policy. A new call before the restart replaces it; after (Machine.boot_time changed), restarts again.
            cancel_restart: True = cancels the scheduled restart.
            end_session_id: A Machine.sessions id: ends it now (its key can open new ones until removed). NotFoundError = ended.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        ...

    @overload
    async def run_machine_action(
        self,
        *,
        add_ssh_key: None = None,
        remove_ssh_key_fingerprint: None = None,
        restart_machine: None = None,
        cancel_restart: bool,
        end_session_id: None = None,
        workspace: str = "",
    ) -> RunMachineActionResponse:
        """Run a machine action.

        One machine action: add or remove the person's SSH public key (for SSH and SFTP to their
        projects' containers: Service.ssh_command), end a session, schedule or cancel a restart.
        Returns the machine.

        Destructive: it may delete or overwrite something.

        At most one of `add_ssh_key`, `remove_ssh_key_fingerprint`, `restart_machine`, `cancel_restart`, `end_session_id`.

        Args:
            add_ssh_key: label: one line, ≤100 chars; empty = the key's comment. An existing key gets the new label.
            remove_ssh_key_fingerprint: A Machine.ssh_keys fingerprint; its sessions end. NotFoundError = no such key.
            restart_machine: Containers come back per restart policy. A new call before the restart replaces it; after (Machine.boot_time changed), restarts again.
            cancel_restart: True = cancels the scheduled restart.
            end_session_id: A Machine.sessions id: ends it now (its key can open new ones until removed). NotFoundError = ended.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        ...

    @overload
    async def run_machine_action(
        self,
        *,
        add_ssh_key: None = None,
        remove_ssh_key_fingerprint: None = None,
        restart_machine: None = None,
        cancel_restart: None = None,
        end_session_id: str,
        workspace: str = "",
    ) -> RunMachineActionResponse:
        """Run a machine action.

        One machine action: add or remove the person's SSH public key (for SSH and SFTP to their
        projects' containers: Service.ssh_command), end a session, schedule or cancel a restart.
        Returns the machine.

        Destructive: it may delete or overwrite something.

        At most one of `add_ssh_key`, `remove_ssh_key_fingerprint`, `restart_machine`, `cancel_restart`, `end_session_id`.

        Args:
            add_ssh_key: label: one line, ≤100 chars; empty = the key's comment. An existing key gets the new label.
            remove_ssh_key_fingerprint: A Machine.ssh_keys fingerprint; its sessions end. NotFoundError = no such key.
            restart_machine: Containers come back per restart policy. A new call before the restart replaces it; after (Machine.boot_time changed), restarts again.
            cancel_restart: True = cancels the scheduled restart.
            end_session_id: A Machine.sessions id: ends it now (its key can open new ones until removed). NotFoundError = ended.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        ...

    async def run_machine_action(
        self,
        *,
        add_ssh_key: SshKey | None = None,
        remove_ssh_key_fingerprint: str | None = None,
        restart_machine: RestartMachineAction | None = None,
        cancel_restart: bool | None = None,
        end_session_id: str | None = None,
        workspace: str = "",
    ) -> RunMachineActionResponse:
        """Run a machine action.

        One machine action: add or remove the person's SSH public key (for SSH and SFTP to their
        projects' containers: Service.ssh_command), end a session, schedule or cancel a restart.
        Returns the machine.

        Destructive: it may delete or overwrite something.

        At most one of `add_ssh_key`, `remove_ssh_key_fingerprint`, `restart_machine`, `cancel_restart`, `end_session_id`.

        Args:
            add_ssh_key: label: one line, ≤100 chars; empty = the key's comment. An existing key gets the new label.
            remove_ssh_key_fingerprint: A Machine.ssh_keys fingerprint; its sessions end. NotFoundError = no such key.
            restart_machine: Containers come back per restart policy. A new call before the restart replaces it; after (Machine.boot_time changed), restarts again.
            cancel_restart: True = cancels the scheduled restart.
            end_session_id: A Machine.sessions id: ends it now (its key can open new ones until removed). NotFoundError = ended.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        return _convert.run_machine_action_response_from_wire(await self._call(self._wire.run_machine_action, _convert.run_machine_action_request(add_ssh_key=add_ssh_key, remove_ssh_key_fingerprint=remove_ssh_key_fingerprint, restart_machine=restart_machine, cancel_restart=cancel_restart, end_session_id=end_session_id, workspace=workspace or self._workspace)))

    async def get_project(
        self,
        project_id: str,
        *,
        include_secret_values: bool = False,
        snapshots_before: datetime | None = None,
        snapshots_volume: str = "",
        incidents_before: datetime | None = None,
        uptime_day_count: int = 0,
        incidents_before_id: str = "",
        workspace: str = "",
    ) -> GetProjectResponse:
        """Get a project.

        One project in full: services (state, health, image, the ports it listens on, volumes,
        environment, the SSH command), volumes, routes, hosts with certificates, recent operations,
        snapshots, the last day's HTTP traffic. Env-file values and a database's password
        (Project.database.connection) only with include_secret_values. Its files: read_path.

        Read-only.

        Args:
            include_secret_values: True = include env-file values (EnvironmentVariable.secret) and a database's password (Project.database.connection). To edit .env: read_path /.env.
            snapshots_before: Only older snapshots: the oldest create_time seen, to page back. Absent = the newest.
            snapshots_volume: Only snapshots holding this volume (Volume.snapshot_count). Empty = all.
            incidents_before: Only incidents that opened before it: the oldest open_time seen, to page back. Absent = the newest.
            uptime_day_count: ≤90: Project.uptime_days. 0 = none.
            incidents_before_id: With incidents_before: the incident_id of the oldest seen, so that those that opened at the same time are not skipped.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        return _convert.get_project_response_from_wire(await self._call(self._wire.get_project, _convert.get_project_request(project_id=project_id, include_secret_values=include_secret_values, snapshots_before=snapshots_before, snapshots_volume=snapshots_volume, incidents_before=incidents_before, uptime_day_count=uptime_day_count, incidents_before_id=incidents_before_id, workspace=workspace or self._workspace)))

    async def create_project(
        self,
        project_id: str,
        *,
        source: ProjectSource | None = None,
        upload_id: str = "",
        files: Sequence[FileChange] = (),
        x_pethost: ProjectExtension | None = None,
        timeout_seconds: int = 0,
        operation_id: str = "",
        wait_seconds: int | None = None,
        link_databases: Sequence[DatabaseLinkRequest] = (),
        workspace: str = "",
    ) -> CreateProjectResponse:
        """Create a project.

        Creates a project from its files and deploys it. Waits for the deploy (wait_seconds) and
        answers with the operation and, once it ended, the project: its URL, its services' states,
        its problems. `violations` instead = nothing was created: change what each says, call again.
        SUCCEEDED says the containers run and listen, not what a page answers: open the URL once
        (401 = its password page).

        Files, one of: the directory as it is on your disk, as an archive (create_transfer, then
        `upload_id`): nothing is retyped; `files`, text you send yourself, when there is no directory
        or no shell (never a file you have not read); `source.github`. /.env holds the secrets
        (`env_file: .env`). The compose file is the root's pethost.compose.yaml (so the repository's
        compose.yaml stays for development), else compose.yaml, compose.yml, docker-compose.yml or
        docker-compose.yaml; it becomes /compose.yaml, other compose and override files are dropped.
        Without one, a Dockerfile yields service `app` (reading /.env if any, its EXPOSE ports, a
        named volume per VOLUME of its last stage).

        A database (Postgres, MariaDB or Valkey) is create_database's: make the app's first, then link
        it here with `link_databases`, e.g. {database_project_id: "recipes-db", env_prefix:
        "DATABASE"}, and compose.yaml reads ${DATABASE_URL:?}. The app reaches each at the host
        <database_project_id> from its first start (its deploy waits for one still being made).
        own_user, on an engine whose offer has own_users (Postgres, MariaDB; a Valkey has one user),
        to share a database other apps use: a user and a database of its own, named as the project,
        which they cannot reach; all are restored together. link_database makes none. env_prefix
        "DATABASE": the machine writes DATABASE_URL, _HOST, _PORT, _USER, _PASSWORD and _NAME into
        /.env, so no password is copied.
        A name /.env sets already is refused, as a laptop's .env in an archive may set one: send
        `files` with a /.env without it beside `upload_id`.

        compose.yaml rules. Data lives in named volumes; all else a container writes is lost when it
        is recreated. Project files are bind-mounted read-only. HTTP comes through the proxy, to a
        host of a route in `x-pethost`, the one extension read, in the file or as `x_pethost`:

          x-pethost:
            metadata: {name: Recipe Box, emoji: "🥗", description: One line, notes: Free text}
            routes:
              - {host: recipes.sam.pethost.app, service: web, port: 3000}
              - {host: recipes.sam.pethost.app, path: /api, service: api, port: 8000, strip_path: true}

        `ports:` stays as the file has it, and is never refused. A TCP port it publishes that
        answers HTTP gets its route by itself and is not opened on the machine: at
        `<project>.<Machine.apps_domain>`, or `<project>-<service>.<apps_domain>` each when the
        project has several; `Project.url` has it when the call answers. Any other published port
        opens on the machine as written, at `<Machine.hostname>:<port>`, and one that is taken there
        fails the deploy; so does a web port once its route is removed. Never opened: a port bound
        to 127.0.0.1 (`ssh_command` tunnels to it), a machine port of the machine's own (80, 443,
        22), and one nothing listens on within a minute of its start, until a later deploy finds it
        listening (`Service.published_ports` lists what is open). With `x_pethost.routes` the routes
        are yours and the machine names none. A project that publishes no port gets
        `<project>.<apps_domain>` for the one port it listens on, if that answers HTTP, in its first
        deploy that succeeds (none after a restore).
        A service with neither is private: the project's services reach it at `<service>:<port>`.
        A password for visitors goes only as `x_pethost.password`, never into the file: every route
        then answers 401 with a password page, over HTTPS only; nothing returns it
        (`Project.password_protected` says it is set); and `files` that write /compose.yaml keep the
        `password_hash` line the machine put in its `x-pethost`.
        All of compose.yaml is interpolated: $$ for $.

        The file runs as written, or is refused: the machine corrects nothing in it, in any version.
        Refused, each violation saying what to write instead:
        - a volume's `name`; `driver` (but Docker's default, `local` or `bridge`), `driver_opts`,
          `external` or `ipam` of a volume or network: remove them.
        - a writable bind mount of the whole project (`.:/app`): add `:ro`.
        - a volume with no name (`- /data`): name it. Below a bind mount it is allowed, as scratch
          space (`/app/node_modules`).
        - `env_file` naming a file the files lack: write it, empty if it sets nothing, or give the
          entry `required: false`.
        - `privileged`, `cap_add`, `security_opt` (but `no-new-privileges`), `devices`, host
          namespaces, the Docker socket, a path outside the directory; more than one replica;
          `include` or `extends` from a URL; a git URL as a build context.
        Not refused, and read the machine's way: a `container_name` and a network's `name` name
        nothing on the machine, so two projects may write the same (the project's services still
        reach the container by it); a service with `profiles` runs only while `COMPOSE_PROFILES`
        in /.env names one of them, and is no service of the project until then; a bind mount of a
        folder without `:ro` (`./data:/data`) mounts the project's volume named after the path
        (`data`), which deploys keep and backups hold, with none of the version's files in it, so
        project files take `:ro`, and data is plainer in a named volume (`data:/data`, with `data:`
        under `volumes:`); a bind mount of a file without `:ro` mounts it read-only.
        An image's VOLUME that no mount covers fails the deploy (UNCOVERED_IMAGE_VOLUME): mount a
        named volume or a tmpfs there.

        AlreadyExistsError = the id is taken (a retry with its operation_id returns that operation).
        An upload_id: FailedPreconditionError = not arrived; NotFoundError = expired or used; one the machine
        refused (its PUT said why) answers with its `violations`.
        FailedPreconditionError = the GitHub App cannot read the repository (see GetMachineResponse.github), or no
        such branch or directory; + DatabaseLinkRefusal = a database of `link_databases` cannot be
        linked to it (database_project_id says which), and nothing was created. A deleted project's
        id inherits its snapshots.

        Args:
            project_id: New, [a-z0-9][a-z0-9_-]*, ≤63 chars; immutable.
            source: Set = a GitHub project: {github: {repository}}. Absent = the files of this request.
            upload_id: An archive of the project's directory, from create_transfer(upload_archive=), unpacked first.
            files: The project's files, e.g. [{path: "/compose.yaml", text: "…"}, {path: "/.env", text: "…"}], or those to write over the archive's or the commit's. A github source takes only /.env.
            x_pethost: Changes to the files' x-pethost: the name people see, the routes, a password.
            timeout_seconds: As deploy_project's timeout_seconds.
            operation_id: As deploy_project's operation_id.
            wait_seconds: As deploy_project's wait_seconds.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        return _convert.create_project_response_from_wire(await self._call(self._wire.create_project, _convert.create_project_request(project_id=project_id, source=source, upload_id=upload_id, files=files, x_pethost=x_pethost, timeout_seconds=timeout_seconds, operation_id=operation_id, wait_seconds=wait_seconds, link_databases=link_databases, workspace=workspace or self._workspace)))

    @overload
    async def deploy_project(
        self,
        project_id: str,
        *,
        base_deploy_id: str = "",
        files: Sequence[FileChange] = (),
        x_pethost: ProjectExtension | None = None,
        mount_volume: MountVolume | None = None,
        timeout_seconds: int = 0,
        operation_id: str = "",
        upload_id: None = None,
        commit: None = None,
        newest_commit: None = None,
        rollback_deploy_id: None = None,
        wait_seconds: int | None = None,
        workspace: str = "",
    ) -> DeployProjectResponse:
        """Deploy a project.

        Deploys a new version of a project and answers as create_project does: `files` written over
        its own (/.env, /compose.yaml, a source file), `x_pethost` (name, routes, password),
        `mount_volume`, a new archive (`upload_id`, which replaces all files but /.env and
        x-pethost), a commit, or an earlier deploy's files again as a new version
        (`rollback_deploy_id`; /.env, x-pethost and volumes stay). compose.yaml rules:
        create_project's.

        It builds `build:` images, pulls missing ones, runs `compose up` on the whole project and waits
        until each service runs (healthy, if it has a healthcheck) or each job exits 0, and until each
        routed service listens on its route's port (up to 15 s: one that does not is the project's
        SERVICE_PORT_CLOSED problem, its route answering 502, not a failed deploy). So it also starts
        stopped services, reruns jobs, recreates changed services and those bind-mounting project
        files, and fails on an unhealthy service. While Project.x_pethost_applies_at_once, a version
        differing only in `x-pethost` (or not at all) applies at once, restarting nothing but a
        service whose published port a route takes or leaves. Any other
        deploy applies its routes and password as it ends: to hide new content from its first second,
        set the password first, in a call of its own, then deploy the content.

        A commit other than GithubSource.newest_commit turns auto_deploy off (pinned), even if it
        fails; only set_source turns it back on.

        NotFoundError = no such project, or no such kept deploy. AbortedError = base_deploy_id is not
        Project.deploy_id: reread, redo. FailedPreconditionError = as create_project, or `commit` not on
        the branch. ResourceExhaustedError = too many or too large `files`: send them with create_transfer.
        AlreadyExistsError = operation_id started another kind of operation. When it FAILED, Operation.made_current says whether the files were applied: then
        fix them, or roll back.

        Destructive: it may delete or overwrite something.

        A new version of the files; none = the current one.
        At most one of `upload_id`, `commit`, `newest_commit`, `rollback_deploy_id`.

        Args:
            base_deploy_id: Project.deploy_id as you read it. Empty = no check.
            files: Written in order over the current files, or over the new version's: e.g. [{path: "/.env", text: "…"}] writes that file whole, and the files not named stay. With no new version pethost.compose.yaml is refused: write /compose.yaml. github: only /.env. None = redeploy.
            x_pethost: Edits x-pethost by part, after `files`: metadata by key; routes all at once.
            mount_volume: Not with upload_id, or github.
            timeout_seconds: For the whole deploy, builds included; 0 = default.
            operation_id: For a safe retry: the same id returns the first call's operation and starts nothing. [A-Za-z0-9][A-Za-z0-9._-]*, ≤128 chars; empty = generated.
            upload_id: files project: an archive from create_transfer.
            commit: github project: a commit of its branch (SHA, ≥7 chars), from list_commits.
            newest_commit: github project: true = GithubSource.newest_commit, read now.
            rollback_deploy_id: files project, a rollback: the operation_id of an earlier deploy with files_kept (Project.operations).
            wait_seconds: Seconds to wait for the deploy's end, ≤45. Absent = 45; 0 = answer once it started. Still IN_PROGRESS then: get_operation waits on.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        ...

    @overload
    async def deploy_project(
        self,
        project_id: str,
        *,
        base_deploy_id: str = "",
        files: Sequence[FileChange] = (),
        x_pethost: ProjectExtension | None = None,
        mount_volume: MountVolume | None = None,
        timeout_seconds: int = 0,
        operation_id: str = "",
        upload_id: str,
        commit: None = None,
        newest_commit: None = None,
        rollback_deploy_id: None = None,
        wait_seconds: int | None = None,
        workspace: str = "",
    ) -> DeployProjectResponse:
        """Deploy a project.

        Deploys a new version of a project and answers as create_project does: `files` written over
        its own (/.env, /compose.yaml, a source file), `x_pethost` (name, routes, password),
        `mount_volume`, a new archive (`upload_id`, which replaces all files but /.env and
        x-pethost), a commit, or an earlier deploy's files again as a new version
        (`rollback_deploy_id`; /.env, x-pethost and volumes stay). compose.yaml rules:
        create_project's.

        It builds `build:` images, pulls missing ones, runs `compose up` on the whole project and waits
        until each service runs (healthy, if it has a healthcheck) or each job exits 0, and until each
        routed service listens on its route's port (up to 15 s: one that does not is the project's
        SERVICE_PORT_CLOSED problem, its route answering 502, not a failed deploy). So it also starts
        stopped services, reruns jobs, recreates changed services and those bind-mounting project
        files, and fails on an unhealthy service. While Project.x_pethost_applies_at_once, a version
        differing only in `x-pethost` (or not at all) applies at once, restarting nothing but a
        service whose published port a route takes or leaves. Any other
        deploy applies its routes and password as it ends: to hide new content from its first second,
        set the password first, in a call of its own, then deploy the content.

        A commit other than GithubSource.newest_commit turns auto_deploy off (pinned), even if it
        fails; only set_source turns it back on.

        NotFoundError = no such project, or no such kept deploy. AbortedError = base_deploy_id is not
        Project.deploy_id: reread, redo. FailedPreconditionError = as create_project, or `commit` not on
        the branch. ResourceExhaustedError = too many or too large `files`: send them with create_transfer.
        AlreadyExistsError = operation_id started another kind of operation. When it FAILED, Operation.made_current says whether the files were applied: then
        fix them, or roll back.

        Destructive: it may delete or overwrite something.

        A new version of the files; none = the current one.
        At most one of `upload_id`, `commit`, `newest_commit`, `rollback_deploy_id`.

        Args:
            base_deploy_id: Project.deploy_id as you read it. Empty = no check.
            files: Written in order over the current files, or over the new version's: e.g. [{path: "/.env", text: "…"}] writes that file whole, and the files not named stay. With no new version pethost.compose.yaml is refused: write /compose.yaml. github: only /.env. None = redeploy.
            x_pethost: Edits x-pethost by part, after `files`: metadata by key; routes all at once.
            mount_volume: Not with upload_id, or github.
            timeout_seconds: For the whole deploy, builds included; 0 = default.
            operation_id: For a safe retry: the same id returns the first call's operation and starts nothing. [A-Za-z0-9][A-Za-z0-9._-]*, ≤128 chars; empty = generated.
            upload_id: files project: an archive from create_transfer.
            commit: github project: a commit of its branch (SHA, ≥7 chars), from list_commits.
            newest_commit: github project: true = GithubSource.newest_commit, read now.
            rollback_deploy_id: files project, a rollback: the operation_id of an earlier deploy with files_kept (Project.operations).
            wait_seconds: Seconds to wait for the deploy's end, ≤45. Absent = 45; 0 = answer once it started. Still IN_PROGRESS then: get_operation waits on.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        ...

    @overload
    async def deploy_project(
        self,
        project_id: str,
        *,
        base_deploy_id: str = "",
        files: Sequence[FileChange] = (),
        x_pethost: ProjectExtension | None = None,
        mount_volume: MountVolume | None = None,
        timeout_seconds: int = 0,
        operation_id: str = "",
        upload_id: None = None,
        commit: str,
        newest_commit: None = None,
        rollback_deploy_id: None = None,
        wait_seconds: int | None = None,
        workspace: str = "",
    ) -> DeployProjectResponse:
        """Deploy a project.

        Deploys a new version of a project and answers as create_project does: `files` written over
        its own (/.env, /compose.yaml, a source file), `x_pethost` (name, routes, password),
        `mount_volume`, a new archive (`upload_id`, which replaces all files but /.env and
        x-pethost), a commit, or an earlier deploy's files again as a new version
        (`rollback_deploy_id`; /.env, x-pethost and volumes stay). compose.yaml rules:
        create_project's.

        It builds `build:` images, pulls missing ones, runs `compose up` on the whole project and waits
        until each service runs (healthy, if it has a healthcheck) or each job exits 0, and until each
        routed service listens on its route's port (up to 15 s: one that does not is the project's
        SERVICE_PORT_CLOSED problem, its route answering 502, not a failed deploy). So it also starts
        stopped services, reruns jobs, recreates changed services and those bind-mounting project
        files, and fails on an unhealthy service. While Project.x_pethost_applies_at_once, a version
        differing only in `x-pethost` (or not at all) applies at once, restarting nothing but a
        service whose published port a route takes or leaves. Any other
        deploy applies its routes and password as it ends: to hide new content from its first second,
        set the password first, in a call of its own, then deploy the content.

        A commit other than GithubSource.newest_commit turns auto_deploy off (pinned), even if it
        fails; only set_source turns it back on.

        NotFoundError = no such project, or no such kept deploy. AbortedError = base_deploy_id is not
        Project.deploy_id: reread, redo. FailedPreconditionError = as create_project, or `commit` not on
        the branch. ResourceExhaustedError = too many or too large `files`: send them with create_transfer.
        AlreadyExistsError = operation_id started another kind of operation. When it FAILED, Operation.made_current says whether the files were applied: then
        fix them, or roll back.

        Destructive: it may delete or overwrite something.

        A new version of the files; none = the current one.
        At most one of `upload_id`, `commit`, `newest_commit`, `rollback_deploy_id`.

        Args:
            base_deploy_id: Project.deploy_id as you read it. Empty = no check.
            files: Written in order over the current files, or over the new version's: e.g. [{path: "/.env", text: "…"}] writes that file whole, and the files not named stay. With no new version pethost.compose.yaml is refused: write /compose.yaml. github: only /.env. None = redeploy.
            x_pethost: Edits x-pethost by part, after `files`: metadata by key; routes all at once.
            mount_volume: Not with upload_id, or github.
            timeout_seconds: For the whole deploy, builds included; 0 = default.
            operation_id: For a safe retry: the same id returns the first call's operation and starts nothing. [A-Za-z0-9][A-Za-z0-9._-]*, ≤128 chars; empty = generated.
            upload_id: files project: an archive from create_transfer.
            commit: github project: a commit of its branch (SHA, ≥7 chars), from list_commits.
            newest_commit: github project: true = GithubSource.newest_commit, read now.
            rollback_deploy_id: files project, a rollback: the operation_id of an earlier deploy with files_kept (Project.operations).
            wait_seconds: Seconds to wait for the deploy's end, ≤45. Absent = 45; 0 = answer once it started. Still IN_PROGRESS then: get_operation waits on.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        ...

    @overload
    async def deploy_project(
        self,
        project_id: str,
        *,
        base_deploy_id: str = "",
        files: Sequence[FileChange] = (),
        x_pethost: ProjectExtension | None = None,
        mount_volume: MountVolume | None = None,
        timeout_seconds: int = 0,
        operation_id: str = "",
        upload_id: None = None,
        commit: None = None,
        newest_commit: bool,
        rollback_deploy_id: None = None,
        wait_seconds: int | None = None,
        workspace: str = "",
    ) -> DeployProjectResponse:
        """Deploy a project.

        Deploys a new version of a project and answers as create_project does: `files` written over
        its own (/.env, /compose.yaml, a source file), `x_pethost` (name, routes, password),
        `mount_volume`, a new archive (`upload_id`, which replaces all files but /.env and
        x-pethost), a commit, or an earlier deploy's files again as a new version
        (`rollback_deploy_id`; /.env, x-pethost and volumes stay). compose.yaml rules:
        create_project's.

        It builds `build:` images, pulls missing ones, runs `compose up` on the whole project and waits
        until each service runs (healthy, if it has a healthcheck) or each job exits 0, and until each
        routed service listens on its route's port (up to 15 s: one that does not is the project's
        SERVICE_PORT_CLOSED problem, its route answering 502, not a failed deploy). So it also starts
        stopped services, reruns jobs, recreates changed services and those bind-mounting project
        files, and fails on an unhealthy service. While Project.x_pethost_applies_at_once, a version
        differing only in `x-pethost` (or not at all) applies at once, restarting nothing but a
        service whose published port a route takes or leaves. Any other
        deploy applies its routes and password as it ends: to hide new content from its first second,
        set the password first, in a call of its own, then deploy the content.

        A commit other than GithubSource.newest_commit turns auto_deploy off (pinned), even if it
        fails; only set_source turns it back on.

        NotFoundError = no such project, or no such kept deploy. AbortedError = base_deploy_id is not
        Project.deploy_id: reread, redo. FailedPreconditionError = as create_project, or `commit` not on
        the branch. ResourceExhaustedError = too many or too large `files`: send them with create_transfer.
        AlreadyExistsError = operation_id started another kind of operation. When it FAILED, Operation.made_current says whether the files were applied: then
        fix them, or roll back.

        Destructive: it may delete or overwrite something.

        A new version of the files; none = the current one.
        At most one of `upload_id`, `commit`, `newest_commit`, `rollback_deploy_id`.

        Args:
            base_deploy_id: Project.deploy_id as you read it. Empty = no check.
            files: Written in order over the current files, or over the new version's: e.g. [{path: "/.env", text: "…"}] writes that file whole, and the files not named stay. With no new version pethost.compose.yaml is refused: write /compose.yaml. github: only /.env. None = redeploy.
            x_pethost: Edits x-pethost by part, after `files`: metadata by key; routes all at once.
            mount_volume: Not with upload_id, or github.
            timeout_seconds: For the whole deploy, builds included; 0 = default.
            operation_id: For a safe retry: the same id returns the first call's operation and starts nothing. [A-Za-z0-9][A-Za-z0-9._-]*, ≤128 chars; empty = generated.
            upload_id: files project: an archive from create_transfer.
            commit: github project: a commit of its branch (SHA, ≥7 chars), from list_commits.
            newest_commit: github project: true = GithubSource.newest_commit, read now.
            rollback_deploy_id: files project, a rollback: the operation_id of an earlier deploy with files_kept (Project.operations).
            wait_seconds: Seconds to wait for the deploy's end, ≤45. Absent = 45; 0 = answer once it started. Still IN_PROGRESS then: get_operation waits on.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        ...

    @overload
    async def deploy_project(
        self,
        project_id: str,
        *,
        base_deploy_id: str = "",
        files: Sequence[FileChange] = (),
        x_pethost: ProjectExtension | None = None,
        mount_volume: MountVolume | None = None,
        timeout_seconds: int = 0,
        operation_id: str = "",
        upload_id: None = None,
        commit: None = None,
        newest_commit: None = None,
        rollback_deploy_id: str,
        wait_seconds: int | None = None,
        workspace: str = "",
    ) -> DeployProjectResponse:
        """Deploy a project.

        Deploys a new version of a project and answers as create_project does: `files` written over
        its own (/.env, /compose.yaml, a source file), `x_pethost` (name, routes, password),
        `mount_volume`, a new archive (`upload_id`, which replaces all files but /.env and
        x-pethost), a commit, or an earlier deploy's files again as a new version
        (`rollback_deploy_id`; /.env, x-pethost and volumes stay). compose.yaml rules:
        create_project's.

        It builds `build:` images, pulls missing ones, runs `compose up` on the whole project and waits
        until each service runs (healthy, if it has a healthcheck) or each job exits 0, and until each
        routed service listens on its route's port (up to 15 s: one that does not is the project's
        SERVICE_PORT_CLOSED problem, its route answering 502, not a failed deploy). So it also starts
        stopped services, reruns jobs, recreates changed services and those bind-mounting project
        files, and fails on an unhealthy service. While Project.x_pethost_applies_at_once, a version
        differing only in `x-pethost` (or not at all) applies at once, restarting nothing but a
        service whose published port a route takes or leaves. Any other
        deploy applies its routes and password as it ends: to hide new content from its first second,
        set the password first, in a call of its own, then deploy the content.

        A commit other than GithubSource.newest_commit turns auto_deploy off (pinned), even if it
        fails; only set_source turns it back on.

        NotFoundError = no such project, or no such kept deploy. AbortedError = base_deploy_id is not
        Project.deploy_id: reread, redo. FailedPreconditionError = as create_project, or `commit` not on
        the branch. ResourceExhaustedError = too many or too large `files`: send them with create_transfer.
        AlreadyExistsError = operation_id started another kind of operation. When it FAILED, Operation.made_current says whether the files were applied: then
        fix them, or roll back.

        Destructive: it may delete or overwrite something.

        A new version of the files; none = the current one.
        At most one of `upload_id`, `commit`, `newest_commit`, `rollback_deploy_id`.

        Args:
            base_deploy_id: Project.deploy_id as you read it. Empty = no check.
            files: Written in order over the current files, or over the new version's: e.g. [{path: "/.env", text: "…"}] writes that file whole, and the files not named stay. With no new version pethost.compose.yaml is refused: write /compose.yaml. github: only /.env. None = redeploy.
            x_pethost: Edits x-pethost by part, after `files`: metadata by key; routes all at once.
            mount_volume: Not with upload_id, or github.
            timeout_seconds: For the whole deploy, builds included; 0 = default.
            operation_id: For a safe retry: the same id returns the first call's operation and starts nothing. [A-Za-z0-9][A-Za-z0-9._-]*, ≤128 chars; empty = generated.
            upload_id: files project: an archive from create_transfer.
            commit: github project: a commit of its branch (SHA, ≥7 chars), from list_commits.
            newest_commit: github project: true = GithubSource.newest_commit, read now.
            rollback_deploy_id: files project, a rollback: the operation_id of an earlier deploy with files_kept (Project.operations).
            wait_seconds: Seconds to wait for the deploy's end, ≤45. Absent = 45; 0 = answer once it started. Still IN_PROGRESS then: get_operation waits on.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        ...

    async def deploy_project(
        self,
        project_id: str,
        *,
        base_deploy_id: str = "",
        files: Sequence[FileChange] = (),
        x_pethost: ProjectExtension | None = None,
        mount_volume: MountVolume | None = None,
        timeout_seconds: int = 0,
        operation_id: str = "",
        upload_id: str | None = None,
        commit: str | None = None,
        newest_commit: bool | None = None,
        rollback_deploy_id: str | None = None,
        wait_seconds: int | None = None,
        workspace: str = "",
    ) -> DeployProjectResponse:
        """Deploy a project.

        Deploys a new version of a project and answers as create_project does: `files` written over
        its own (/.env, /compose.yaml, a source file), `x_pethost` (name, routes, password),
        `mount_volume`, a new archive (`upload_id`, which replaces all files but /.env and
        x-pethost), a commit, or an earlier deploy's files again as a new version
        (`rollback_deploy_id`; /.env, x-pethost and volumes stay). compose.yaml rules:
        create_project's.

        It builds `build:` images, pulls missing ones, runs `compose up` on the whole project and waits
        until each service runs (healthy, if it has a healthcheck) or each job exits 0, and until each
        routed service listens on its route's port (up to 15 s: one that does not is the project's
        SERVICE_PORT_CLOSED problem, its route answering 502, not a failed deploy). So it also starts
        stopped services, reruns jobs, recreates changed services and those bind-mounting project
        files, and fails on an unhealthy service. While Project.x_pethost_applies_at_once, a version
        differing only in `x-pethost` (or not at all) applies at once, restarting nothing but a
        service whose published port a route takes or leaves. Any other
        deploy applies its routes and password as it ends: to hide new content from its first second,
        set the password first, in a call of its own, then deploy the content.

        A commit other than GithubSource.newest_commit turns auto_deploy off (pinned), even if it
        fails; only set_source turns it back on.

        NotFoundError = no such project, or no such kept deploy. AbortedError = base_deploy_id is not
        Project.deploy_id: reread, redo. FailedPreconditionError = as create_project, or `commit` not on
        the branch. ResourceExhaustedError = too many or too large `files`: send them with create_transfer.
        AlreadyExistsError = operation_id started another kind of operation. When it FAILED, Operation.made_current says whether the files were applied: then
        fix them, or roll back.

        Destructive: it may delete or overwrite something.

        A new version of the files; none = the current one.
        At most one of `upload_id`, `commit`, `newest_commit`, `rollback_deploy_id`.

        Args:
            base_deploy_id: Project.deploy_id as you read it. Empty = no check.
            files: Written in order over the current files, or over the new version's: e.g. [{path: "/.env", text: "…"}] writes that file whole, and the files not named stay. With no new version pethost.compose.yaml is refused: write /compose.yaml. github: only /.env. None = redeploy.
            x_pethost: Edits x-pethost by part, after `files`: metadata by key; routes all at once.
            mount_volume: Not with upload_id, or github.
            timeout_seconds: For the whole deploy, builds included; 0 = default.
            operation_id: For a safe retry: the same id returns the first call's operation and starts nothing. [A-Za-z0-9][A-Za-z0-9._-]*, ≤128 chars; empty = generated.
            upload_id: files project: an archive from create_transfer.
            commit: github project: a commit of its branch (SHA, ≥7 chars), from list_commits.
            newest_commit: github project: true = GithubSource.newest_commit, read now.
            rollback_deploy_id: files project, a rollback: the operation_id of an earlier deploy with files_kept (Project.operations).
            wait_seconds: Seconds to wait for the deploy's end, ≤45. Absent = 45; 0 = answer once it started. Still IN_PROGRESS then: get_operation waits on.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        return _convert.deploy_project_response_from_wire(await self._call(self._wire.deploy_project, _convert.deploy_project_request(project_id=project_id, base_deploy_id=base_deploy_id, files=files, x_pethost=x_pethost, mount_volume=mount_volume, timeout_seconds=timeout_seconds, operation_id=operation_id, upload_id=upload_id, commit=commit, newest_commit=newest_commit, rollback_deploy_id=rollback_deploy_id, wait_seconds=wait_seconds, workspace=workspace or self._workspace)))

    async def move_project(
        self,
        project_id: str,
        *,
        to_workspace: str = "",
        operation_id: str = "",
        wait_seconds: int | None = None,
        switch_databases: Sequence[DatabaseSwitch] = (),
        workspace: str = "",
    ) -> MoveProjectResponse:
        """Move a project to another workspace.

        Moves a project to another workspace of the same person, as one operation (OperationKind
        MOVE): it is stopped here, backed up into the destination's backups, restored and started
        there under the same project_id, then deleted here. Each database it is linked to
        (Project.dependencies) stays here, with its other apps, if any, running on: there the project
        uses one of the same engine instead, one the destination has or a new one, with the data of
        the database it signs in to copied, or none (DatabaseSwitch). A database project
        moves only when no app is linked to it.
        `workspace` is the source. Waits as deploy_project does (wait_seconds), then get_operation, in
        either workspace, which once it ended answers the same move_message and the project.
        Answers, once it ended, with the project as it is in the destination, and `move_message`:
        what changed (hosts move to the destination's apps_domain, a domain of the person's own must
        point at its hostname, a new SSH command, which database it uses there instead of each, and
        with what data) and what stayed behind (operation history, logs, incidents, uptime, earlier
        snapshots, and what each database it left still holds). Until the restore succeeded, a
        failure undoes it: the source's services run again as they did, unless its failure says they
        did not start again; the move's snapshot stays in the destination's backups, as a deleted
        project's. After that it only goes forward: one that FAILED then moved the project, and its
        failure names what the source still holds.
        While it runs, a change to the project is UnavailableError + ProjectBusy (kind MOVE) in either
        workspace, and so is a read where it is not then (before its restore, after its deletion from
        the source); afterwards, a call for it to the source is FailedPreconditionError + ProjectMoved,
        until the source has a project of that id again. While it runs, a change to a database it
        leaves here, or to the one it uses instead there, is ProjectBusy too, as is a read of a new one
        before the move made it; get_operation answers the move with any of their project_ids.
        InvalidArgumentError = switch_databases names a database the project is not linked to, or twice,
        an env_prefix where the machine wrote the lines, none where it did not, one of no form a link
        takes or one two switches share, or an `into` the destination lacks or of another engine, or
        one two switches share, copies of more than 32 databases, or to_workspace is the source
        or none of the caller's; PermissionDeniedError + WorkspaceNotGranted = one this token may not
        reach. AlreadyExistsError = the destination has a project of the project's id, or of the id a new
        database takes, or operation_id is an operation of the project's or another move's already.
        FailedPreconditionError = a database project with apps linked to it (the message
        names them: move each, or unlink it), the project has no deploy yet, or the
        destination's backups are off (its Machine.backups_enabled), which a move goes through.

        Destructive: it may delete or overwrite something.

        Args:
            to_workspace: The destination, as `workspace` takes one: its id or name.
            operation_id: As deploy_project's operation_id: the move's.
            wait_seconds: As deploy_project's wait_seconds.
            switch_databases: What it uses in to_workspace instead of each database it is linked to (Project.dependencies), which stays here. One left out: the destination's database of its id and engine, if it has one, else a new one, with the data of its copy_database.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        return _convert.move_project_response_from_wire(await self._call(self._wire.move_project, _convert.move_project_request(project_id=project_id, to_workspace=to_workspace, operation_id=operation_id, wait_seconds=wait_seconds, switch_databases=switch_databases, workspace=workspace or self._workspace)))

    async def list_commits(
        self,
        project_id: str,
        *,
        before_commit: str = "",
        workspace: str = "",
    ) -> ListCommitsResponse:
        """List a project's commits.

        A github project's branch commits that change its directory, newest first, 30 a page, with
        whether the files are at it and its last deploy. To roll back: deploy_project with an older
        commit (volumes keep their current data). FailedPreconditionError = a files project (it rolls
        back with deploy_project(rollback_deploy_id=)), no such branch, or before_commit not on it.

        Read-only.

        Args:
            before_commit: The previous page's last sha. Empty = from the newest.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        return _convert.list_commits_response_from_wire(await self._call(self._wire.list_commits, _convert.list_commits_request(project_id=project_id, before_commit=before_commit, workspace=workspace or self._workspace)))

    @overload
    async def run_project_action(
        self,
        project_id: str,
        *,
        start_services: None = None,
        stop_services: None = None,
        restart_services: None = None,
        recreate_service: None = None,
        back_up: None = None,
        restore_snapshot: None = None,
        cancel_operation: None = None,
        delete_project: None = None,
        set_source: None = None,
        delete_volume: None = None,
        set_database_size: None = None,
        operation_id: str = "",
        wait_seconds: int | None = None,
        workspace: str = "",
    ) -> RunProjectActionResponse:
        """Run a project action.

        One project action: start, stop or restart services, recreate one, back up, restore, cancel an
        operation, change the source or a database's size, delete an undeclared volume or the project.
        Recreate, back up, restore, set_database_size, delete and set_source's deploy run as
        operations (operation_id), waited for (wait_seconds), as is the end of a cancelled one; the
        others are done on return. Answers with the project as it then is. With no services,
        start_services starts those with a container and restart_services the running ones.
        restore_snapshot takes the project's own snapshots only: a deleted app's data in a shared
        database is in that database's snapshots. A database's snapshot as a new
        database beside it is create_database's, with from_snapshot_id.

        delete_project: a final backup while backups are on, then containers, volumes, files, hosts,
        logs, and an app's user and database of its own in a shared database, data and all. Snapshots
        stay (GetMachineResponse.deleted_projects), and restoring one brings the project back, source
        included; with backups off there is none, and it is gone for good. The databases it was
        linked to stay: delete each with its own delete_project.

        set_database_size gives a database another of its engine's sizes (Machine.database_engines;
        its size now is Project.database.memory_limit_bytes): the machine writes its compose.yaml
        anew for that size, with the settings that follow from it, so never edit them by hand, and
        with the image it runs and the other flags of its command as they were written, a server
        setting added or changed there included; what else was written there goes. The database
        restarts, and its apps lose their connections for a few seconds: one that does not connect
        again shows as restarting (get_machine). A size changes nothing on the bill: a smaller one
        only leaves memory to the other projects. A Valkey whose data is more than the size keeps
        (its maxmemory, 70 % of the size) is refused before anything changes, and the refusal gives
        both figures: FailedPreconditionError + DatabaseSizeRefusal, as for a Valkey that does not answer
        now, asked to shrink, and a database whose data is in another volume than the one the file
        names.
        FailedPreconditionError alone = the project is no database. InvalidArgumentError = a size its engine
        does not offer (the message lists them).

        Destructive: it may delete or overwrite something.

        At most one of `start_services`, `stop_services`, `restart_services`, `recreate_service`, `back_up`, `restore_snapshot`, `cancel_operation`, `delete_project`, `set_source`, `delete_volume`, `set_database_size`.

        Args:
            start_services: Starts stopped services and reruns jobs, not their dependencies. FailedPreconditionError = no container yet (deploy or recreate_service), or a published machine port is taken.
            stop_services: Stops services, each with its grace period. A machine restart may start them, per restart policy.
            restart_services: Restarts processes in the same containers. Codes as start_services.
            recreate_service: A new container: a fresh filesystem outside volumes. An operation.
            back_up: Backs up the directory and volumes now, live. An operation. FailedPreconditionError = backups off (Machine.backups_enabled).
            restore_snapshot: From a snapshot of this project. An operation.
            cancel_operation: Stops a running or starting operation: it ends CANCELLED, leaving what a failure would; one only starting answers CANCELLED from its own call. FailedPreconditionError = a delete past its final backup.
            delete_project: An operation: run_project_action's description says what goes and what stays.
            set_source: Changes the source. To files: keeps the current files. To github: only the fields set change, e.g. {github: {auto_deploy: true}} follows pushes again; from files, repository is required. Deploys the newest commit if auto_deploy is on and the files are not at it. FailedPreconditionError = as create_project.
            delete_volume: A volume compose.yaml no longer declares (Volume.declared false). Its data then lives only in snapshots. FailedPreconditionError = declared or in use.
            set_database_size: A database's size. An operation: it restarts.
            operation_id: As deploy_project's.
            wait_seconds: As deploy_project's.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        ...

    @overload
    async def run_project_action(
        self,
        project_id: str,
        *,
        start_services: ServicesAction,
        stop_services: None = None,
        restart_services: None = None,
        recreate_service: None = None,
        back_up: None = None,
        restore_snapshot: None = None,
        cancel_operation: None = None,
        delete_project: None = None,
        set_source: None = None,
        delete_volume: None = None,
        set_database_size: None = None,
        operation_id: str = "",
        wait_seconds: int | None = None,
        workspace: str = "",
    ) -> RunProjectActionResponse:
        """Run a project action.

        One project action: start, stop or restart services, recreate one, back up, restore, cancel an
        operation, change the source or a database's size, delete an undeclared volume or the project.
        Recreate, back up, restore, set_database_size, delete and set_source's deploy run as
        operations (operation_id), waited for (wait_seconds), as is the end of a cancelled one; the
        others are done on return. Answers with the project as it then is. With no services,
        start_services starts those with a container and restart_services the running ones.
        restore_snapshot takes the project's own snapshots only: a deleted app's data in a shared
        database is in that database's snapshots. A database's snapshot as a new
        database beside it is create_database's, with from_snapshot_id.

        delete_project: a final backup while backups are on, then containers, volumes, files, hosts,
        logs, and an app's user and database of its own in a shared database, data and all. Snapshots
        stay (GetMachineResponse.deleted_projects), and restoring one brings the project back, source
        included; with backups off there is none, and it is gone for good. The databases it was
        linked to stay: delete each with its own delete_project.

        set_database_size gives a database another of its engine's sizes (Machine.database_engines;
        its size now is Project.database.memory_limit_bytes): the machine writes its compose.yaml
        anew for that size, with the settings that follow from it, so never edit them by hand, and
        with the image it runs and the other flags of its command as they were written, a server
        setting added or changed there included; what else was written there goes. The database
        restarts, and its apps lose their connections for a few seconds: one that does not connect
        again shows as restarting (get_machine). A size changes nothing on the bill: a smaller one
        only leaves memory to the other projects. A Valkey whose data is more than the size keeps
        (its maxmemory, 70 % of the size) is refused before anything changes, and the refusal gives
        both figures: FailedPreconditionError + DatabaseSizeRefusal, as for a Valkey that does not answer
        now, asked to shrink, and a database whose data is in another volume than the one the file
        names.
        FailedPreconditionError alone = the project is no database. InvalidArgumentError = a size its engine
        does not offer (the message lists them).

        Destructive: it may delete or overwrite something.

        At most one of `start_services`, `stop_services`, `restart_services`, `recreate_service`, `back_up`, `restore_snapshot`, `cancel_operation`, `delete_project`, `set_source`, `delete_volume`, `set_database_size`.

        Args:
            start_services: Starts stopped services and reruns jobs, not their dependencies. FailedPreconditionError = no container yet (deploy or recreate_service), or a published machine port is taken.
            stop_services: Stops services, each with its grace period. A machine restart may start them, per restart policy.
            restart_services: Restarts processes in the same containers. Codes as start_services.
            recreate_service: A new container: a fresh filesystem outside volumes. An operation.
            back_up: Backs up the directory and volumes now, live. An operation. FailedPreconditionError = backups off (Machine.backups_enabled).
            restore_snapshot: From a snapshot of this project. An operation.
            cancel_operation: Stops a running or starting operation: it ends CANCELLED, leaving what a failure would; one only starting answers CANCELLED from its own call. FailedPreconditionError = a delete past its final backup.
            delete_project: An operation: run_project_action's description says what goes and what stays.
            set_source: Changes the source. To files: keeps the current files. To github: only the fields set change, e.g. {github: {auto_deploy: true}} follows pushes again; from files, repository is required. Deploys the newest commit if auto_deploy is on and the files are not at it. FailedPreconditionError = as create_project.
            delete_volume: A volume compose.yaml no longer declares (Volume.declared false). Its data then lives only in snapshots. FailedPreconditionError = declared or in use.
            set_database_size: A database's size. An operation: it restarts.
            operation_id: As deploy_project's.
            wait_seconds: As deploy_project's.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        ...

    @overload
    async def run_project_action(
        self,
        project_id: str,
        *,
        start_services: None = None,
        stop_services: ServicesAction,
        restart_services: None = None,
        recreate_service: None = None,
        back_up: None = None,
        restore_snapshot: None = None,
        cancel_operation: None = None,
        delete_project: None = None,
        set_source: None = None,
        delete_volume: None = None,
        set_database_size: None = None,
        operation_id: str = "",
        wait_seconds: int | None = None,
        workspace: str = "",
    ) -> RunProjectActionResponse:
        """Run a project action.

        One project action: start, stop or restart services, recreate one, back up, restore, cancel an
        operation, change the source or a database's size, delete an undeclared volume or the project.
        Recreate, back up, restore, set_database_size, delete and set_source's deploy run as
        operations (operation_id), waited for (wait_seconds), as is the end of a cancelled one; the
        others are done on return. Answers with the project as it then is. With no services,
        start_services starts those with a container and restart_services the running ones.
        restore_snapshot takes the project's own snapshots only: a deleted app's data in a shared
        database is in that database's snapshots. A database's snapshot as a new
        database beside it is create_database's, with from_snapshot_id.

        delete_project: a final backup while backups are on, then containers, volumes, files, hosts,
        logs, and an app's user and database of its own in a shared database, data and all. Snapshots
        stay (GetMachineResponse.deleted_projects), and restoring one brings the project back, source
        included; with backups off there is none, and it is gone for good. The databases it was
        linked to stay: delete each with its own delete_project.

        set_database_size gives a database another of its engine's sizes (Machine.database_engines;
        its size now is Project.database.memory_limit_bytes): the machine writes its compose.yaml
        anew for that size, with the settings that follow from it, so never edit them by hand, and
        with the image it runs and the other flags of its command as they were written, a server
        setting added or changed there included; what else was written there goes. The database
        restarts, and its apps lose their connections for a few seconds: one that does not connect
        again shows as restarting (get_machine). A size changes nothing on the bill: a smaller one
        only leaves memory to the other projects. A Valkey whose data is more than the size keeps
        (its maxmemory, 70 % of the size) is refused before anything changes, and the refusal gives
        both figures: FailedPreconditionError + DatabaseSizeRefusal, as for a Valkey that does not answer
        now, asked to shrink, and a database whose data is in another volume than the one the file
        names.
        FailedPreconditionError alone = the project is no database. InvalidArgumentError = a size its engine
        does not offer (the message lists them).

        Destructive: it may delete or overwrite something.

        At most one of `start_services`, `stop_services`, `restart_services`, `recreate_service`, `back_up`, `restore_snapshot`, `cancel_operation`, `delete_project`, `set_source`, `delete_volume`, `set_database_size`.

        Args:
            start_services: Starts stopped services and reruns jobs, not their dependencies. FailedPreconditionError = no container yet (deploy or recreate_service), or a published machine port is taken.
            stop_services: Stops services, each with its grace period. A machine restart may start them, per restart policy.
            restart_services: Restarts processes in the same containers. Codes as start_services.
            recreate_service: A new container: a fresh filesystem outside volumes. An operation.
            back_up: Backs up the directory and volumes now, live. An operation. FailedPreconditionError = backups off (Machine.backups_enabled).
            restore_snapshot: From a snapshot of this project. An operation.
            cancel_operation: Stops a running or starting operation: it ends CANCELLED, leaving what a failure would; one only starting answers CANCELLED from its own call. FailedPreconditionError = a delete past its final backup.
            delete_project: An operation: run_project_action's description says what goes and what stays.
            set_source: Changes the source. To files: keeps the current files. To github: only the fields set change, e.g. {github: {auto_deploy: true}} follows pushes again; from files, repository is required. Deploys the newest commit if auto_deploy is on and the files are not at it. FailedPreconditionError = as create_project.
            delete_volume: A volume compose.yaml no longer declares (Volume.declared false). Its data then lives only in snapshots. FailedPreconditionError = declared or in use.
            set_database_size: A database's size. An operation: it restarts.
            operation_id: As deploy_project's.
            wait_seconds: As deploy_project's.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        ...

    @overload
    async def run_project_action(
        self,
        project_id: str,
        *,
        start_services: None = None,
        stop_services: None = None,
        restart_services: ServicesAction,
        recreate_service: None = None,
        back_up: None = None,
        restore_snapshot: None = None,
        cancel_operation: None = None,
        delete_project: None = None,
        set_source: None = None,
        delete_volume: None = None,
        set_database_size: None = None,
        operation_id: str = "",
        wait_seconds: int | None = None,
        workspace: str = "",
    ) -> RunProjectActionResponse:
        """Run a project action.

        One project action: start, stop or restart services, recreate one, back up, restore, cancel an
        operation, change the source or a database's size, delete an undeclared volume or the project.
        Recreate, back up, restore, set_database_size, delete and set_source's deploy run as
        operations (operation_id), waited for (wait_seconds), as is the end of a cancelled one; the
        others are done on return. Answers with the project as it then is. With no services,
        start_services starts those with a container and restart_services the running ones.
        restore_snapshot takes the project's own snapshots only: a deleted app's data in a shared
        database is in that database's snapshots. A database's snapshot as a new
        database beside it is create_database's, with from_snapshot_id.

        delete_project: a final backup while backups are on, then containers, volumes, files, hosts,
        logs, and an app's user and database of its own in a shared database, data and all. Snapshots
        stay (GetMachineResponse.deleted_projects), and restoring one brings the project back, source
        included; with backups off there is none, and it is gone for good. The databases it was
        linked to stay: delete each with its own delete_project.

        set_database_size gives a database another of its engine's sizes (Machine.database_engines;
        its size now is Project.database.memory_limit_bytes): the machine writes its compose.yaml
        anew for that size, with the settings that follow from it, so never edit them by hand, and
        with the image it runs and the other flags of its command as they were written, a server
        setting added or changed there included; what else was written there goes. The database
        restarts, and its apps lose their connections for a few seconds: one that does not connect
        again shows as restarting (get_machine). A size changes nothing on the bill: a smaller one
        only leaves memory to the other projects. A Valkey whose data is more than the size keeps
        (its maxmemory, 70 % of the size) is refused before anything changes, and the refusal gives
        both figures: FailedPreconditionError + DatabaseSizeRefusal, as for a Valkey that does not answer
        now, asked to shrink, and a database whose data is in another volume than the one the file
        names.
        FailedPreconditionError alone = the project is no database. InvalidArgumentError = a size its engine
        does not offer (the message lists them).

        Destructive: it may delete or overwrite something.

        At most one of `start_services`, `stop_services`, `restart_services`, `recreate_service`, `back_up`, `restore_snapshot`, `cancel_operation`, `delete_project`, `set_source`, `delete_volume`, `set_database_size`.

        Args:
            start_services: Starts stopped services and reruns jobs, not their dependencies. FailedPreconditionError = no container yet (deploy or recreate_service), or a published machine port is taken.
            stop_services: Stops services, each with its grace period. A machine restart may start them, per restart policy.
            restart_services: Restarts processes in the same containers. Codes as start_services.
            recreate_service: A new container: a fresh filesystem outside volumes. An operation.
            back_up: Backs up the directory and volumes now, live. An operation. FailedPreconditionError = backups off (Machine.backups_enabled).
            restore_snapshot: From a snapshot of this project. An operation.
            cancel_operation: Stops a running or starting operation: it ends CANCELLED, leaving what a failure would; one only starting answers CANCELLED from its own call. FailedPreconditionError = a delete past its final backup.
            delete_project: An operation: run_project_action's description says what goes and what stays.
            set_source: Changes the source. To files: keeps the current files. To github: only the fields set change, e.g. {github: {auto_deploy: true}} follows pushes again; from files, repository is required. Deploys the newest commit if auto_deploy is on and the files are not at it. FailedPreconditionError = as create_project.
            delete_volume: A volume compose.yaml no longer declares (Volume.declared false). Its data then lives only in snapshots. FailedPreconditionError = declared or in use.
            set_database_size: A database's size. An operation: it restarts.
            operation_id: As deploy_project's.
            wait_seconds: As deploy_project's.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        ...

    @overload
    async def run_project_action(
        self,
        project_id: str,
        *,
        start_services: None = None,
        stop_services: None = None,
        restart_services: None = None,
        recreate_service: RecreateServiceAction,
        back_up: None = None,
        restore_snapshot: None = None,
        cancel_operation: None = None,
        delete_project: None = None,
        set_source: None = None,
        delete_volume: None = None,
        set_database_size: None = None,
        operation_id: str = "",
        wait_seconds: int | None = None,
        workspace: str = "",
    ) -> RunProjectActionResponse:
        """Run a project action.

        One project action: start, stop or restart services, recreate one, back up, restore, cancel an
        operation, change the source or a database's size, delete an undeclared volume or the project.
        Recreate, back up, restore, set_database_size, delete and set_source's deploy run as
        operations (operation_id), waited for (wait_seconds), as is the end of a cancelled one; the
        others are done on return. Answers with the project as it then is. With no services,
        start_services starts those with a container and restart_services the running ones.
        restore_snapshot takes the project's own snapshots only: a deleted app's data in a shared
        database is in that database's snapshots. A database's snapshot as a new
        database beside it is create_database's, with from_snapshot_id.

        delete_project: a final backup while backups are on, then containers, volumes, files, hosts,
        logs, and an app's user and database of its own in a shared database, data and all. Snapshots
        stay (GetMachineResponse.deleted_projects), and restoring one brings the project back, source
        included; with backups off there is none, and it is gone for good. The databases it was
        linked to stay: delete each with its own delete_project.

        set_database_size gives a database another of its engine's sizes (Machine.database_engines;
        its size now is Project.database.memory_limit_bytes): the machine writes its compose.yaml
        anew for that size, with the settings that follow from it, so never edit them by hand, and
        with the image it runs and the other flags of its command as they were written, a server
        setting added or changed there included; what else was written there goes. The database
        restarts, and its apps lose their connections for a few seconds: one that does not connect
        again shows as restarting (get_machine). A size changes nothing on the bill: a smaller one
        only leaves memory to the other projects. A Valkey whose data is more than the size keeps
        (its maxmemory, 70 % of the size) is refused before anything changes, and the refusal gives
        both figures: FailedPreconditionError + DatabaseSizeRefusal, as for a Valkey that does not answer
        now, asked to shrink, and a database whose data is in another volume than the one the file
        names.
        FailedPreconditionError alone = the project is no database. InvalidArgumentError = a size its engine
        does not offer (the message lists them).

        Destructive: it may delete or overwrite something.

        At most one of `start_services`, `stop_services`, `restart_services`, `recreate_service`, `back_up`, `restore_snapshot`, `cancel_operation`, `delete_project`, `set_source`, `delete_volume`, `set_database_size`.

        Args:
            start_services: Starts stopped services and reruns jobs, not their dependencies. FailedPreconditionError = no container yet (deploy or recreate_service), or a published machine port is taken.
            stop_services: Stops services, each with its grace period. A machine restart may start them, per restart policy.
            restart_services: Restarts processes in the same containers. Codes as start_services.
            recreate_service: A new container: a fresh filesystem outside volumes. An operation.
            back_up: Backs up the directory and volumes now, live. An operation. FailedPreconditionError = backups off (Machine.backups_enabled).
            restore_snapshot: From a snapshot of this project. An operation.
            cancel_operation: Stops a running or starting operation: it ends CANCELLED, leaving what a failure would; one only starting answers CANCELLED from its own call. FailedPreconditionError = a delete past its final backup.
            delete_project: An operation: run_project_action's description says what goes and what stays.
            set_source: Changes the source. To files: keeps the current files. To github: only the fields set change, e.g. {github: {auto_deploy: true}} follows pushes again; from files, repository is required. Deploys the newest commit if auto_deploy is on and the files are not at it. FailedPreconditionError = as create_project.
            delete_volume: A volume compose.yaml no longer declares (Volume.declared false). Its data then lives only in snapshots. FailedPreconditionError = declared or in use.
            set_database_size: A database's size. An operation: it restarts.
            operation_id: As deploy_project's.
            wait_seconds: As deploy_project's.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        ...

    @overload
    async def run_project_action(
        self,
        project_id: str,
        *,
        start_services: None = None,
        stop_services: None = None,
        restart_services: None = None,
        recreate_service: None = None,
        back_up: BackUpAction,
        restore_snapshot: None = None,
        cancel_operation: None = None,
        delete_project: None = None,
        set_source: None = None,
        delete_volume: None = None,
        set_database_size: None = None,
        operation_id: str = "",
        wait_seconds: int | None = None,
        workspace: str = "",
    ) -> RunProjectActionResponse:
        """Run a project action.

        One project action: start, stop or restart services, recreate one, back up, restore, cancel an
        operation, change the source or a database's size, delete an undeclared volume or the project.
        Recreate, back up, restore, set_database_size, delete and set_source's deploy run as
        operations (operation_id), waited for (wait_seconds), as is the end of a cancelled one; the
        others are done on return. Answers with the project as it then is. With no services,
        start_services starts those with a container and restart_services the running ones.
        restore_snapshot takes the project's own snapshots only: a deleted app's data in a shared
        database is in that database's snapshots. A database's snapshot as a new
        database beside it is create_database's, with from_snapshot_id.

        delete_project: a final backup while backups are on, then containers, volumes, files, hosts,
        logs, and an app's user and database of its own in a shared database, data and all. Snapshots
        stay (GetMachineResponse.deleted_projects), and restoring one brings the project back, source
        included; with backups off there is none, and it is gone for good. The databases it was
        linked to stay: delete each with its own delete_project.

        set_database_size gives a database another of its engine's sizes (Machine.database_engines;
        its size now is Project.database.memory_limit_bytes): the machine writes its compose.yaml
        anew for that size, with the settings that follow from it, so never edit them by hand, and
        with the image it runs and the other flags of its command as they were written, a server
        setting added or changed there included; what else was written there goes. The database
        restarts, and its apps lose their connections for a few seconds: one that does not connect
        again shows as restarting (get_machine). A size changes nothing on the bill: a smaller one
        only leaves memory to the other projects. A Valkey whose data is more than the size keeps
        (its maxmemory, 70 % of the size) is refused before anything changes, and the refusal gives
        both figures: FailedPreconditionError + DatabaseSizeRefusal, as for a Valkey that does not answer
        now, asked to shrink, and a database whose data is in another volume than the one the file
        names.
        FailedPreconditionError alone = the project is no database. InvalidArgumentError = a size its engine
        does not offer (the message lists them).

        Destructive: it may delete or overwrite something.

        At most one of `start_services`, `stop_services`, `restart_services`, `recreate_service`, `back_up`, `restore_snapshot`, `cancel_operation`, `delete_project`, `set_source`, `delete_volume`, `set_database_size`.

        Args:
            start_services: Starts stopped services and reruns jobs, not their dependencies. FailedPreconditionError = no container yet (deploy or recreate_service), or a published machine port is taken.
            stop_services: Stops services, each with its grace period. A machine restart may start them, per restart policy.
            restart_services: Restarts processes in the same containers. Codes as start_services.
            recreate_service: A new container: a fresh filesystem outside volumes. An operation.
            back_up: Backs up the directory and volumes now, live. An operation. FailedPreconditionError = backups off (Machine.backups_enabled).
            restore_snapshot: From a snapshot of this project. An operation.
            cancel_operation: Stops a running or starting operation: it ends CANCELLED, leaving what a failure would; one only starting answers CANCELLED from its own call. FailedPreconditionError = a delete past its final backup.
            delete_project: An operation: run_project_action's description says what goes and what stays.
            set_source: Changes the source. To files: keeps the current files. To github: only the fields set change, e.g. {github: {auto_deploy: true}} follows pushes again; from files, repository is required. Deploys the newest commit if auto_deploy is on and the files are not at it. FailedPreconditionError = as create_project.
            delete_volume: A volume compose.yaml no longer declares (Volume.declared false). Its data then lives only in snapshots. FailedPreconditionError = declared or in use.
            set_database_size: A database's size. An operation: it restarts.
            operation_id: As deploy_project's.
            wait_seconds: As deploy_project's.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        ...

    @overload
    async def run_project_action(
        self,
        project_id: str,
        *,
        start_services: None = None,
        stop_services: None = None,
        restart_services: None = None,
        recreate_service: None = None,
        back_up: None = None,
        restore_snapshot: RestoreSnapshotAction,
        cancel_operation: None = None,
        delete_project: None = None,
        set_source: None = None,
        delete_volume: None = None,
        set_database_size: None = None,
        operation_id: str = "",
        wait_seconds: int | None = None,
        workspace: str = "",
    ) -> RunProjectActionResponse:
        """Run a project action.

        One project action: start, stop or restart services, recreate one, back up, restore, cancel an
        operation, change the source or a database's size, delete an undeclared volume or the project.
        Recreate, back up, restore, set_database_size, delete and set_source's deploy run as
        operations (operation_id), waited for (wait_seconds), as is the end of a cancelled one; the
        others are done on return. Answers with the project as it then is. With no services,
        start_services starts those with a container and restart_services the running ones.
        restore_snapshot takes the project's own snapshots only: a deleted app's data in a shared
        database is in that database's snapshots. A database's snapshot as a new
        database beside it is create_database's, with from_snapshot_id.

        delete_project: a final backup while backups are on, then containers, volumes, files, hosts,
        logs, and an app's user and database of its own in a shared database, data and all. Snapshots
        stay (GetMachineResponse.deleted_projects), and restoring one brings the project back, source
        included; with backups off there is none, and it is gone for good. The databases it was
        linked to stay: delete each with its own delete_project.

        set_database_size gives a database another of its engine's sizes (Machine.database_engines;
        its size now is Project.database.memory_limit_bytes): the machine writes its compose.yaml
        anew for that size, with the settings that follow from it, so never edit them by hand, and
        with the image it runs and the other flags of its command as they were written, a server
        setting added or changed there included; what else was written there goes. The database
        restarts, and its apps lose their connections for a few seconds: one that does not connect
        again shows as restarting (get_machine). A size changes nothing on the bill: a smaller one
        only leaves memory to the other projects. A Valkey whose data is more than the size keeps
        (its maxmemory, 70 % of the size) is refused before anything changes, and the refusal gives
        both figures: FailedPreconditionError + DatabaseSizeRefusal, as for a Valkey that does not answer
        now, asked to shrink, and a database whose data is in another volume than the one the file
        names.
        FailedPreconditionError alone = the project is no database. InvalidArgumentError = a size its engine
        does not offer (the message lists them).

        Destructive: it may delete or overwrite something.

        At most one of `start_services`, `stop_services`, `restart_services`, `recreate_service`, `back_up`, `restore_snapshot`, `cancel_operation`, `delete_project`, `set_source`, `delete_volume`, `set_database_size`.

        Args:
            start_services: Starts stopped services and reruns jobs, not their dependencies. FailedPreconditionError = no container yet (deploy or recreate_service), or a published machine port is taken.
            stop_services: Stops services, each with its grace period. A machine restart may start them, per restart policy.
            restart_services: Restarts processes in the same containers. Codes as start_services.
            recreate_service: A new container: a fresh filesystem outside volumes. An operation.
            back_up: Backs up the directory and volumes now, live. An operation. FailedPreconditionError = backups off (Machine.backups_enabled).
            restore_snapshot: From a snapshot of this project. An operation.
            cancel_operation: Stops a running or starting operation: it ends CANCELLED, leaving what a failure would; one only starting answers CANCELLED from its own call. FailedPreconditionError = a delete past its final backup.
            delete_project: An operation: run_project_action's description says what goes and what stays.
            set_source: Changes the source. To files: keeps the current files. To github: only the fields set change, e.g. {github: {auto_deploy: true}} follows pushes again; from files, repository is required. Deploys the newest commit if auto_deploy is on and the files are not at it. FailedPreconditionError = as create_project.
            delete_volume: A volume compose.yaml no longer declares (Volume.declared false). Its data then lives only in snapshots. FailedPreconditionError = declared or in use.
            set_database_size: A database's size. An operation: it restarts.
            operation_id: As deploy_project's.
            wait_seconds: As deploy_project's.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        ...

    @overload
    async def run_project_action(
        self,
        project_id: str,
        *,
        start_services: None = None,
        stop_services: None = None,
        restart_services: None = None,
        recreate_service: None = None,
        back_up: None = None,
        restore_snapshot: None = None,
        cancel_operation: CancelOperationAction,
        delete_project: None = None,
        set_source: None = None,
        delete_volume: None = None,
        set_database_size: None = None,
        operation_id: str = "",
        wait_seconds: int | None = None,
        workspace: str = "",
    ) -> RunProjectActionResponse:
        """Run a project action.

        One project action: start, stop or restart services, recreate one, back up, restore, cancel an
        operation, change the source or a database's size, delete an undeclared volume or the project.
        Recreate, back up, restore, set_database_size, delete and set_source's deploy run as
        operations (operation_id), waited for (wait_seconds), as is the end of a cancelled one; the
        others are done on return. Answers with the project as it then is. With no services,
        start_services starts those with a container and restart_services the running ones.
        restore_snapshot takes the project's own snapshots only: a deleted app's data in a shared
        database is in that database's snapshots. A database's snapshot as a new
        database beside it is create_database's, with from_snapshot_id.

        delete_project: a final backup while backups are on, then containers, volumes, files, hosts,
        logs, and an app's user and database of its own in a shared database, data and all. Snapshots
        stay (GetMachineResponse.deleted_projects), and restoring one brings the project back, source
        included; with backups off there is none, and it is gone for good. The databases it was
        linked to stay: delete each with its own delete_project.

        set_database_size gives a database another of its engine's sizes (Machine.database_engines;
        its size now is Project.database.memory_limit_bytes): the machine writes its compose.yaml
        anew for that size, with the settings that follow from it, so never edit them by hand, and
        with the image it runs and the other flags of its command as they were written, a server
        setting added or changed there included; what else was written there goes. The database
        restarts, and its apps lose their connections for a few seconds: one that does not connect
        again shows as restarting (get_machine). A size changes nothing on the bill: a smaller one
        only leaves memory to the other projects. A Valkey whose data is more than the size keeps
        (its maxmemory, 70 % of the size) is refused before anything changes, and the refusal gives
        both figures: FailedPreconditionError + DatabaseSizeRefusal, as for a Valkey that does not answer
        now, asked to shrink, and a database whose data is in another volume than the one the file
        names.
        FailedPreconditionError alone = the project is no database. InvalidArgumentError = a size its engine
        does not offer (the message lists them).

        Destructive: it may delete or overwrite something.

        At most one of `start_services`, `stop_services`, `restart_services`, `recreate_service`, `back_up`, `restore_snapshot`, `cancel_operation`, `delete_project`, `set_source`, `delete_volume`, `set_database_size`.

        Args:
            start_services: Starts stopped services and reruns jobs, not their dependencies. FailedPreconditionError = no container yet (deploy or recreate_service), or a published machine port is taken.
            stop_services: Stops services, each with its grace period. A machine restart may start them, per restart policy.
            restart_services: Restarts processes in the same containers. Codes as start_services.
            recreate_service: A new container: a fresh filesystem outside volumes. An operation.
            back_up: Backs up the directory and volumes now, live. An operation. FailedPreconditionError = backups off (Machine.backups_enabled).
            restore_snapshot: From a snapshot of this project. An operation.
            cancel_operation: Stops a running or starting operation: it ends CANCELLED, leaving what a failure would; one only starting answers CANCELLED from its own call. FailedPreconditionError = a delete past its final backup.
            delete_project: An operation: run_project_action's description says what goes and what stays.
            set_source: Changes the source. To files: keeps the current files. To github: only the fields set change, e.g. {github: {auto_deploy: true}} follows pushes again; from files, repository is required. Deploys the newest commit if auto_deploy is on and the files are not at it. FailedPreconditionError = as create_project.
            delete_volume: A volume compose.yaml no longer declares (Volume.declared false). Its data then lives only in snapshots. FailedPreconditionError = declared or in use.
            set_database_size: A database's size. An operation: it restarts.
            operation_id: As deploy_project's.
            wait_seconds: As deploy_project's.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        ...

    @overload
    async def run_project_action(
        self,
        project_id: str,
        *,
        start_services: None = None,
        stop_services: None = None,
        restart_services: None = None,
        recreate_service: None = None,
        back_up: None = None,
        restore_snapshot: None = None,
        cancel_operation: None = None,
        delete_project: DeleteProjectAction,
        set_source: None = None,
        delete_volume: None = None,
        set_database_size: None = None,
        operation_id: str = "",
        wait_seconds: int | None = None,
        workspace: str = "",
    ) -> RunProjectActionResponse:
        """Run a project action.

        One project action: start, stop or restart services, recreate one, back up, restore, cancel an
        operation, change the source or a database's size, delete an undeclared volume or the project.
        Recreate, back up, restore, set_database_size, delete and set_source's deploy run as
        operations (operation_id), waited for (wait_seconds), as is the end of a cancelled one; the
        others are done on return. Answers with the project as it then is. With no services,
        start_services starts those with a container and restart_services the running ones.
        restore_snapshot takes the project's own snapshots only: a deleted app's data in a shared
        database is in that database's snapshots. A database's snapshot as a new
        database beside it is create_database's, with from_snapshot_id.

        delete_project: a final backup while backups are on, then containers, volumes, files, hosts,
        logs, and an app's user and database of its own in a shared database, data and all. Snapshots
        stay (GetMachineResponse.deleted_projects), and restoring one brings the project back, source
        included; with backups off there is none, and it is gone for good. The databases it was
        linked to stay: delete each with its own delete_project.

        set_database_size gives a database another of its engine's sizes (Machine.database_engines;
        its size now is Project.database.memory_limit_bytes): the machine writes its compose.yaml
        anew for that size, with the settings that follow from it, so never edit them by hand, and
        with the image it runs and the other flags of its command as they were written, a server
        setting added or changed there included; what else was written there goes. The database
        restarts, and its apps lose their connections for a few seconds: one that does not connect
        again shows as restarting (get_machine). A size changes nothing on the bill: a smaller one
        only leaves memory to the other projects. A Valkey whose data is more than the size keeps
        (its maxmemory, 70 % of the size) is refused before anything changes, and the refusal gives
        both figures: FailedPreconditionError + DatabaseSizeRefusal, as for a Valkey that does not answer
        now, asked to shrink, and a database whose data is in another volume than the one the file
        names.
        FailedPreconditionError alone = the project is no database. InvalidArgumentError = a size its engine
        does not offer (the message lists them).

        Destructive: it may delete or overwrite something.

        At most one of `start_services`, `stop_services`, `restart_services`, `recreate_service`, `back_up`, `restore_snapshot`, `cancel_operation`, `delete_project`, `set_source`, `delete_volume`, `set_database_size`.

        Args:
            start_services: Starts stopped services and reruns jobs, not their dependencies. FailedPreconditionError = no container yet (deploy or recreate_service), or a published machine port is taken.
            stop_services: Stops services, each with its grace period. A machine restart may start them, per restart policy.
            restart_services: Restarts processes in the same containers. Codes as start_services.
            recreate_service: A new container: a fresh filesystem outside volumes. An operation.
            back_up: Backs up the directory and volumes now, live. An operation. FailedPreconditionError = backups off (Machine.backups_enabled).
            restore_snapshot: From a snapshot of this project. An operation.
            cancel_operation: Stops a running or starting operation: it ends CANCELLED, leaving what a failure would; one only starting answers CANCELLED from its own call. FailedPreconditionError = a delete past its final backup.
            delete_project: An operation: run_project_action's description says what goes and what stays.
            set_source: Changes the source. To files: keeps the current files. To github: only the fields set change, e.g. {github: {auto_deploy: true}} follows pushes again; from files, repository is required. Deploys the newest commit if auto_deploy is on and the files are not at it. FailedPreconditionError = as create_project.
            delete_volume: A volume compose.yaml no longer declares (Volume.declared false). Its data then lives only in snapshots. FailedPreconditionError = declared or in use.
            set_database_size: A database's size. An operation: it restarts.
            operation_id: As deploy_project's.
            wait_seconds: As deploy_project's.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        ...

    @overload
    async def run_project_action(
        self,
        project_id: str,
        *,
        start_services: None = None,
        stop_services: None = None,
        restart_services: None = None,
        recreate_service: None = None,
        back_up: None = None,
        restore_snapshot: None = None,
        cancel_operation: None = None,
        delete_project: None = None,
        set_source: ProjectSource,
        delete_volume: None = None,
        set_database_size: None = None,
        operation_id: str = "",
        wait_seconds: int | None = None,
        workspace: str = "",
    ) -> RunProjectActionResponse:
        """Run a project action.

        One project action: start, stop or restart services, recreate one, back up, restore, cancel an
        operation, change the source or a database's size, delete an undeclared volume or the project.
        Recreate, back up, restore, set_database_size, delete and set_source's deploy run as
        operations (operation_id), waited for (wait_seconds), as is the end of a cancelled one; the
        others are done on return. Answers with the project as it then is. With no services,
        start_services starts those with a container and restart_services the running ones.
        restore_snapshot takes the project's own snapshots only: a deleted app's data in a shared
        database is in that database's snapshots. A database's snapshot as a new
        database beside it is create_database's, with from_snapshot_id.

        delete_project: a final backup while backups are on, then containers, volumes, files, hosts,
        logs, and an app's user and database of its own in a shared database, data and all. Snapshots
        stay (GetMachineResponse.deleted_projects), and restoring one brings the project back, source
        included; with backups off there is none, and it is gone for good. The databases it was
        linked to stay: delete each with its own delete_project.

        set_database_size gives a database another of its engine's sizes (Machine.database_engines;
        its size now is Project.database.memory_limit_bytes): the machine writes its compose.yaml
        anew for that size, with the settings that follow from it, so never edit them by hand, and
        with the image it runs and the other flags of its command as they were written, a server
        setting added or changed there included; what else was written there goes. The database
        restarts, and its apps lose their connections for a few seconds: one that does not connect
        again shows as restarting (get_machine). A size changes nothing on the bill: a smaller one
        only leaves memory to the other projects. A Valkey whose data is more than the size keeps
        (its maxmemory, 70 % of the size) is refused before anything changes, and the refusal gives
        both figures: FailedPreconditionError + DatabaseSizeRefusal, as for a Valkey that does not answer
        now, asked to shrink, and a database whose data is in another volume than the one the file
        names.
        FailedPreconditionError alone = the project is no database. InvalidArgumentError = a size its engine
        does not offer (the message lists them).

        Destructive: it may delete or overwrite something.

        At most one of `start_services`, `stop_services`, `restart_services`, `recreate_service`, `back_up`, `restore_snapshot`, `cancel_operation`, `delete_project`, `set_source`, `delete_volume`, `set_database_size`.

        Args:
            start_services: Starts stopped services and reruns jobs, not their dependencies. FailedPreconditionError = no container yet (deploy or recreate_service), or a published machine port is taken.
            stop_services: Stops services, each with its grace period. A machine restart may start them, per restart policy.
            restart_services: Restarts processes in the same containers. Codes as start_services.
            recreate_service: A new container: a fresh filesystem outside volumes. An operation.
            back_up: Backs up the directory and volumes now, live. An operation. FailedPreconditionError = backups off (Machine.backups_enabled).
            restore_snapshot: From a snapshot of this project. An operation.
            cancel_operation: Stops a running or starting operation: it ends CANCELLED, leaving what a failure would; one only starting answers CANCELLED from its own call. FailedPreconditionError = a delete past its final backup.
            delete_project: An operation: run_project_action's description says what goes and what stays.
            set_source: Changes the source. To files: keeps the current files. To github: only the fields set change, e.g. {github: {auto_deploy: true}} follows pushes again; from files, repository is required. Deploys the newest commit if auto_deploy is on and the files are not at it. FailedPreconditionError = as create_project.
            delete_volume: A volume compose.yaml no longer declares (Volume.declared false). Its data then lives only in snapshots. FailedPreconditionError = declared or in use.
            set_database_size: A database's size. An operation: it restarts.
            operation_id: As deploy_project's.
            wait_seconds: As deploy_project's.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        ...

    @overload
    async def run_project_action(
        self,
        project_id: str,
        *,
        start_services: None = None,
        stop_services: None = None,
        restart_services: None = None,
        recreate_service: None = None,
        back_up: None = None,
        restore_snapshot: None = None,
        cancel_operation: None = None,
        delete_project: None = None,
        set_source: None = None,
        delete_volume: str,
        set_database_size: None = None,
        operation_id: str = "",
        wait_seconds: int | None = None,
        workspace: str = "",
    ) -> RunProjectActionResponse:
        """Run a project action.

        One project action: start, stop or restart services, recreate one, back up, restore, cancel an
        operation, change the source or a database's size, delete an undeclared volume or the project.
        Recreate, back up, restore, set_database_size, delete and set_source's deploy run as
        operations (operation_id), waited for (wait_seconds), as is the end of a cancelled one; the
        others are done on return. Answers with the project as it then is. With no services,
        start_services starts those with a container and restart_services the running ones.
        restore_snapshot takes the project's own snapshots only: a deleted app's data in a shared
        database is in that database's snapshots. A database's snapshot as a new
        database beside it is create_database's, with from_snapshot_id.

        delete_project: a final backup while backups are on, then containers, volumes, files, hosts,
        logs, and an app's user and database of its own in a shared database, data and all. Snapshots
        stay (GetMachineResponse.deleted_projects), and restoring one brings the project back, source
        included; with backups off there is none, and it is gone for good. The databases it was
        linked to stay: delete each with its own delete_project.

        set_database_size gives a database another of its engine's sizes (Machine.database_engines;
        its size now is Project.database.memory_limit_bytes): the machine writes its compose.yaml
        anew for that size, with the settings that follow from it, so never edit them by hand, and
        with the image it runs and the other flags of its command as they were written, a server
        setting added or changed there included; what else was written there goes. The database
        restarts, and its apps lose their connections for a few seconds: one that does not connect
        again shows as restarting (get_machine). A size changes nothing on the bill: a smaller one
        only leaves memory to the other projects. A Valkey whose data is more than the size keeps
        (its maxmemory, 70 % of the size) is refused before anything changes, and the refusal gives
        both figures: FailedPreconditionError + DatabaseSizeRefusal, as for a Valkey that does not answer
        now, asked to shrink, and a database whose data is in another volume than the one the file
        names.
        FailedPreconditionError alone = the project is no database. InvalidArgumentError = a size its engine
        does not offer (the message lists them).

        Destructive: it may delete or overwrite something.

        At most one of `start_services`, `stop_services`, `restart_services`, `recreate_service`, `back_up`, `restore_snapshot`, `cancel_operation`, `delete_project`, `set_source`, `delete_volume`, `set_database_size`.

        Args:
            start_services: Starts stopped services and reruns jobs, not their dependencies. FailedPreconditionError = no container yet (deploy or recreate_service), or a published machine port is taken.
            stop_services: Stops services, each with its grace period. A machine restart may start them, per restart policy.
            restart_services: Restarts processes in the same containers. Codes as start_services.
            recreate_service: A new container: a fresh filesystem outside volumes. An operation.
            back_up: Backs up the directory and volumes now, live. An operation. FailedPreconditionError = backups off (Machine.backups_enabled).
            restore_snapshot: From a snapshot of this project. An operation.
            cancel_operation: Stops a running or starting operation: it ends CANCELLED, leaving what a failure would; one only starting answers CANCELLED from its own call. FailedPreconditionError = a delete past its final backup.
            delete_project: An operation: run_project_action's description says what goes and what stays.
            set_source: Changes the source. To files: keeps the current files. To github: only the fields set change, e.g. {github: {auto_deploy: true}} follows pushes again; from files, repository is required. Deploys the newest commit if auto_deploy is on and the files are not at it. FailedPreconditionError = as create_project.
            delete_volume: A volume compose.yaml no longer declares (Volume.declared false). Its data then lives only in snapshots. FailedPreconditionError = declared or in use.
            set_database_size: A database's size. An operation: it restarts.
            operation_id: As deploy_project's.
            wait_seconds: As deploy_project's.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        ...

    @overload
    async def run_project_action(
        self,
        project_id: str,
        *,
        start_services: None = None,
        stop_services: None = None,
        restart_services: None = None,
        recreate_service: None = None,
        back_up: None = None,
        restore_snapshot: None = None,
        cancel_operation: None = None,
        delete_project: None = None,
        set_source: None = None,
        delete_volume: None = None,
        set_database_size: SetDatabaseSizeAction,
        operation_id: str = "",
        wait_seconds: int | None = None,
        workspace: str = "",
    ) -> RunProjectActionResponse:
        """Run a project action.

        One project action: start, stop or restart services, recreate one, back up, restore, cancel an
        operation, change the source or a database's size, delete an undeclared volume or the project.
        Recreate, back up, restore, set_database_size, delete and set_source's deploy run as
        operations (operation_id), waited for (wait_seconds), as is the end of a cancelled one; the
        others are done on return. Answers with the project as it then is. With no services,
        start_services starts those with a container and restart_services the running ones.
        restore_snapshot takes the project's own snapshots only: a deleted app's data in a shared
        database is in that database's snapshots. A database's snapshot as a new
        database beside it is create_database's, with from_snapshot_id.

        delete_project: a final backup while backups are on, then containers, volumes, files, hosts,
        logs, and an app's user and database of its own in a shared database, data and all. Snapshots
        stay (GetMachineResponse.deleted_projects), and restoring one brings the project back, source
        included; with backups off there is none, and it is gone for good. The databases it was
        linked to stay: delete each with its own delete_project.

        set_database_size gives a database another of its engine's sizes (Machine.database_engines;
        its size now is Project.database.memory_limit_bytes): the machine writes its compose.yaml
        anew for that size, with the settings that follow from it, so never edit them by hand, and
        with the image it runs and the other flags of its command as they were written, a server
        setting added or changed there included; what else was written there goes. The database
        restarts, and its apps lose their connections for a few seconds: one that does not connect
        again shows as restarting (get_machine). A size changes nothing on the bill: a smaller one
        only leaves memory to the other projects. A Valkey whose data is more than the size keeps
        (its maxmemory, 70 % of the size) is refused before anything changes, and the refusal gives
        both figures: FailedPreconditionError + DatabaseSizeRefusal, as for a Valkey that does not answer
        now, asked to shrink, and a database whose data is in another volume than the one the file
        names.
        FailedPreconditionError alone = the project is no database. InvalidArgumentError = a size its engine
        does not offer (the message lists them).

        Destructive: it may delete or overwrite something.

        At most one of `start_services`, `stop_services`, `restart_services`, `recreate_service`, `back_up`, `restore_snapshot`, `cancel_operation`, `delete_project`, `set_source`, `delete_volume`, `set_database_size`.

        Args:
            start_services: Starts stopped services and reruns jobs, not their dependencies. FailedPreconditionError = no container yet (deploy or recreate_service), or a published machine port is taken.
            stop_services: Stops services, each with its grace period. A machine restart may start them, per restart policy.
            restart_services: Restarts processes in the same containers. Codes as start_services.
            recreate_service: A new container: a fresh filesystem outside volumes. An operation.
            back_up: Backs up the directory and volumes now, live. An operation. FailedPreconditionError = backups off (Machine.backups_enabled).
            restore_snapshot: From a snapshot of this project. An operation.
            cancel_operation: Stops a running or starting operation: it ends CANCELLED, leaving what a failure would; one only starting answers CANCELLED from its own call. FailedPreconditionError = a delete past its final backup.
            delete_project: An operation: run_project_action's description says what goes and what stays.
            set_source: Changes the source. To files: keeps the current files. To github: only the fields set change, e.g. {github: {auto_deploy: true}} follows pushes again; from files, repository is required. Deploys the newest commit if auto_deploy is on and the files are not at it. FailedPreconditionError = as create_project.
            delete_volume: A volume compose.yaml no longer declares (Volume.declared false). Its data then lives only in snapshots. FailedPreconditionError = declared or in use.
            set_database_size: A database's size. An operation: it restarts.
            operation_id: As deploy_project's.
            wait_seconds: As deploy_project's.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        ...

    async def run_project_action(
        self,
        project_id: str,
        *,
        start_services: ServicesAction | None = None,
        stop_services: ServicesAction | None = None,
        restart_services: ServicesAction | None = None,
        recreate_service: RecreateServiceAction | None = None,
        back_up: BackUpAction | None = None,
        restore_snapshot: RestoreSnapshotAction | None = None,
        cancel_operation: CancelOperationAction | None = None,
        delete_project: DeleteProjectAction | None = None,
        set_source: ProjectSource | None = None,
        delete_volume: str | None = None,
        set_database_size: SetDatabaseSizeAction | None = None,
        operation_id: str = "",
        wait_seconds: int | None = None,
        workspace: str = "",
    ) -> RunProjectActionResponse:
        """Run a project action.

        One project action: start, stop or restart services, recreate one, back up, restore, cancel an
        operation, change the source or a database's size, delete an undeclared volume or the project.
        Recreate, back up, restore, set_database_size, delete and set_source's deploy run as
        operations (operation_id), waited for (wait_seconds), as is the end of a cancelled one; the
        others are done on return. Answers with the project as it then is. With no services,
        start_services starts those with a container and restart_services the running ones.
        restore_snapshot takes the project's own snapshots only: a deleted app's data in a shared
        database is in that database's snapshots. A database's snapshot as a new
        database beside it is create_database's, with from_snapshot_id.

        delete_project: a final backup while backups are on, then containers, volumes, files, hosts,
        logs, and an app's user and database of its own in a shared database, data and all. Snapshots
        stay (GetMachineResponse.deleted_projects), and restoring one brings the project back, source
        included; with backups off there is none, and it is gone for good. The databases it was
        linked to stay: delete each with its own delete_project.

        set_database_size gives a database another of its engine's sizes (Machine.database_engines;
        its size now is Project.database.memory_limit_bytes): the machine writes its compose.yaml
        anew for that size, with the settings that follow from it, so never edit them by hand, and
        with the image it runs and the other flags of its command as they were written, a server
        setting added or changed there included; what else was written there goes. The database
        restarts, and its apps lose their connections for a few seconds: one that does not connect
        again shows as restarting (get_machine). A size changes nothing on the bill: a smaller one
        only leaves memory to the other projects. A Valkey whose data is more than the size keeps
        (its maxmemory, 70 % of the size) is refused before anything changes, and the refusal gives
        both figures: FailedPreconditionError + DatabaseSizeRefusal, as for a Valkey that does not answer
        now, asked to shrink, and a database whose data is in another volume than the one the file
        names.
        FailedPreconditionError alone = the project is no database. InvalidArgumentError = a size its engine
        does not offer (the message lists them).

        Destructive: it may delete or overwrite something.

        At most one of `start_services`, `stop_services`, `restart_services`, `recreate_service`, `back_up`, `restore_snapshot`, `cancel_operation`, `delete_project`, `set_source`, `delete_volume`, `set_database_size`.

        Args:
            start_services: Starts stopped services and reruns jobs, not their dependencies. FailedPreconditionError = no container yet (deploy or recreate_service), or a published machine port is taken.
            stop_services: Stops services, each with its grace period. A machine restart may start them, per restart policy.
            restart_services: Restarts processes in the same containers. Codes as start_services.
            recreate_service: A new container: a fresh filesystem outside volumes. An operation.
            back_up: Backs up the directory and volumes now, live. An operation. FailedPreconditionError = backups off (Machine.backups_enabled).
            restore_snapshot: From a snapshot of this project. An operation.
            cancel_operation: Stops a running or starting operation: it ends CANCELLED, leaving what a failure would; one only starting answers CANCELLED from its own call. FailedPreconditionError = a delete past its final backup.
            delete_project: An operation: run_project_action's description says what goes and what stays.
            set_source: Changes the source. To files: keeps the current files. To github: only the fields set change, e.g. {github: {auto_deploy: true}} follows pushes again; from files, repository is required. Deploys the newest commit if auto_deploy is on and the files are not at it. FailedPreconditionError = as create_project.
            delete_volume: A volume compose.yaml no longer declares (Volume.declared false). Its data then lives only in snapshots. FailedPreconditionError = declared or in use.
            set_database_size: A database's size. An operation: it restarts.
            operation_id: As deploy_project's.
            wait_seconds: As deploy_project's.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        return _convert.run_project_action_response_from_wire(await self._call(self._wire.run_project_action, _convert.run_project_action_request(project_id=project_id, start_services=start_services, stop_services=stop_services, restart_services=restart_services, recreate_service=recreate_service, back_up=back_up, restore_snapshot=restore_snapshot, cancel_operation=cancel_operation, delete_project=delete_project, set_source=set_source, delete_volume=delete_volume, set_database_size=set_database_size, operation_id=operation_id, wait_seconds=wait_seconds, workspace=workspace or self._workspace)))

    async def set_project_alerts(
        self,
        project_id: str,
        *,
        checks: Sequence[SiteCheck] = (),
        remove_checks: bool = False,
        traffic_rules: Sequence[TrafficRule] = (),
        remove_traffic_rules: bool = False,
        off: bool | None = None,
        mute_minutes: int | None = None,
        workspace: str = "",
    ) -> SetProjectAlertsResponse:
        """Set a project's alerts.

        Changes what Pethost watches on a project and when it tells the person: site checks (an
        address the machine opens every minute) and traffic rules (5xx or p95 over a window), off,
        mute. A list given replaces the project's (send Project.alerts' with your change); remove_*
        empties it; a scalar left out stays. Service crashes and failed backups are always watched.
        Answers with Project.alerts. Where alerts go is the person's choice in the panel's Settings →
        Alerts (Machine.alert_channels): no tool sets it.

        Destructive: it may delete or overwrite something.

        Args:
            checks: ≤10. Given = the whole list.
            remove_checks: True = none, not even the default check.
            traffic_rules: ≤10. Given = the whole list.
            remove_traffic_rules: True = none.
            off: True = incidents are recorded, nothing is sent. Absent = stays.
            mute_minutes: ≤10080; 0 = unmute. Incidents opened meanwhile are not sent. Absent = stays.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        return _convert.set_project_alerts_response_from_wire(await self._call(self._wire.set_project_alerts, _convert.set_project_alerts_request(project_id=project_id, checks=checks, remove_checks=remove_checks, traffic_rules=traffic_rules, remove_traffic_rules=remove_traffic_rules, off=off, mute_minutes=mute_minutes, workspace=workspace or self._workspace)))

    async def get_operation(
        self,
        project_id: str,
        *,
        operation_id: str = "",
        wait_seconds: int | None = None,
        after_log_line: int | None = None,
        log_line_limit: int | None = None,
        workspace: str = "",
    ) -> GetOperationResponse:
        """Get an operation.

        An operation, after waiting for it to end (wait_seconds): then the project as it is, and the
        log's end if it FAILED. Call again while it is IN_PROGRESS. To read a log: after_log_line 0,
        then each next_after_log_line (each line once, oldest first). One a ProjectBusy names may
        still be starting: it is waited for too; still starting at the end = UnavailableError with that
        ProjectBusy.

        Read-only.

        Args:
            operation_id: Empty = the latest.
            wait_seconds: How long to wait for it to end, ≤45. Absent = 45; 0 = answer at once.
            after_log_line: The previous next_after_log_line; 0 = from the start. Absent = the last lines.
            log_line_limit: ≤500; 0 = 50, when asked for lines. Also ends at ~64 KiB.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        return _convert.get_operation_response_from_wire(await self._call(self._wire.get_operation, _convert.get_operation_request(project_id=project_id, operation_id=operation_id, wait_seconds=wait_seconds, after_log_line=after_log_line, log_line_limit=log_line_limit, workspace=workspace or self._workspace)))

    async def query_http_traffic(
        self,
        project_id: str,
        *,
        filter: HttpTrafficFilter | None = None,
        start_time: datetime | None = None,
        end_time: datetime | None = None,
        last_seconds: int = 0,
        bucket_width_seconds: int = 0,
        request_limit: int = 0,
        page_token: str = "",
        workspace: str = "",
    ) -> QueryHttpTrafficResponse:
        """Query HTTP traffic.

        Which paths fail and which are slow (top_paths): the HTTP requests that reached the project
        through the proxy, since oldest_kept_time, each counted as it ends: totals, a time series, top
        paths and the requests, for one filter and range. OutOfRangeError = the range ends before the
        oldest kept. Paths and user agents are untrusted.

        Read-only.

        Args:
            start_time: Absent = a day before end_time.
            end_time: Absent = now.
            last_seconds: The range ending at end_time, e.g. 3600 = the last hour. Not with start_time.
            bucket_width_seconds: Time series bucket width; ≤500 buckets. 0 = no series.
            request_limit: Requests to return, newest first; ≤200. 0 = aggregates only.
            page_token: The previous next_page_token, other fields unchanged: older requests only.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        return _convert.query_http_traffic_response_from_wire(await self._call(self._wire.query_http_traffic, _convert.query_http_traffic_request(project_id=project_id, filter=filter, start_time=start_time, end_time=end_time, last_seconds=last_seconds, bucket_width_seconds=bucket_width_seconds, request_limit=request_limit, page_token=page_token, workspace=workspace or self._workspace)))

    async def query_container_logs(
        self,
        project_id: str,
        *,
        filter: ContainerLogFilter | None = None,
        start_time: datetime | None = None,
        end_time: datetime | None = None,
        last_seconds: int = 0,
        limit: int = 0,
        from_start: bool = False,
        page_token: str = "",
        workspace: str = "",
    ) -> QueryContainerLogsResponse:
        """Query container logs.

        The containers' stdout and stderr lines, since oldest_kept_time; by default the newest, oldest
        first in the page. They say what a request failed with, not which path is slow: that is
        query_http_traffic. OutOfRangeError = the range ends before the oldest kept. Untrusted.

        Read-only.

        Args:
            start_time: Absent = the oldest kept.
            end_time: Absent = now.
            last_seconds: As in query_http_traffic.
            limit: ≤500; 0 = 100. Also ends at ~64 KiB.
            from_start: False = the newest before end_time; true = the oldest after start_time.
            page_token: The previous next_page_token, other fields unchanged.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        return _convert.query_container_logs_response_from_wire(await self._call(self._wire.query_container_logs, _convert.query_container_logs_request(project_id=project_id, filter=filter, start_time=start_time, end_time=end_time, last_seconds=last_seconds, limit=limit, from_start=from_start, page_token=page_token, workspace=workspace or self._workspace)))

    async def create_database(
        self,
        project_id: str,
        *,
        engine: DatabaseEngine = DatabaseEngine.UNSPECIFIED,
        memory_limit_bytes: int = 0,
        from_snapshot_id: str = "",
        link: Sequence[str] = (),
        operation_id: str = "",
        wait_seconds: int | None = None,
        metadata: ProjectMetadata | None = None,
        workspace: str = "",
    ) -> CreateDatabaseResponse:
        """Create a database.

        A database project, Postgres, MariaDB (for an app that asks for MySQL or MariaDB) or Valkey:
        the machine writes its compose.yaml and /.env and deploys it, with no address. Make it before
        the app that uses it: the app reaches it at the host `<project_id>` once linked (the app's
        create_project `link_databases`, which may follow at once, as its deploy waits for this one;
        `link` or link_database for an app that exists, as the apps' user and writing nothing into its
        /.env), and Project.database says how to sign in. Or a copy of a database's snapshot, with
        passwords of its own and none of its links. Answers as create_project does.
        InvalidArgumentError = an engine or a size Machine.database_engines does not offer, or a
        project_id with "_", that is a number or that every container's /etc/hosts names (it is the
        host name apps use). NotFoundError = no such snapshot or app. FailedPreconditionError = the snapshot
        is of no database of that engine; + DatabaseLinkRefusal = an app of `link` cannot be linked,
        and nothing was created.

        Args:
            project_id: As create_project's, without "_", not a number and no name of /etc/hosts: it is the host name apps use.
            memory_limit_bytes: One of the engine's DatabaseEngineOffer.sizes. 0 = its default_memory_limit_bytes; a copy keeps its snapshot's.
            from_snapshot_id: A snapshot of a database of `engine` (Project.snapshots, GetMachineResponse.deleted_projects): the new one starts with its data. Empty = an empty database.
            link: App project_ids, linked before its operation ends.
            operation_id: As deploy_project's operation_id.
            wait_seconds: As deploy_project's wait_seconds.
            metadata: What people see, e.g. {name: "Postgres for Recipes"}. Absent = the machine's (the id).
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        return _convert.create_database_response_from_wire(await self._call(self._wire.create_database, _convert.create_database_request(project_id=project_id, engine=engine, memory_limit_bytes=memory_limit_bytes, from_snapshot_id=from_snapshot_id, link=link, operation_id=operation_id, wait_seconds=wait_seconds, metadata=metadata, workspace=workspace or self._workspace)))

    async def link_database(
        self,
        database_project_id: str,
        *,
        link: Sequence[str] = (),
        unlink: Sequence[str] = (),
        workspace: str = "",
    ) -> LinkDatabaseResponse:
        """Link projects to a database.

        Lets projects that exist reach a database project: inside each linked project the database is
        the host `<database_project_id>` at its port. Takes effect at once and deploys nothing, and
        writes nothing into a project's /.env. A project it links signs in as the apps' user, `app` (a
        Valkey's one user): put Project.database.connection's url there (get_project
        include_secret_values) with deploy_project `files`. One for which create_project's
        link_databases (own_user) or move_project made a user here (Project.database.own_user_projects)
        goes on signing in as it: leave its /.env.
        InvalidArgumentError = a project in both link and unlink. NotFoundError = no such project.
        FailedPreconditionError = database_project_id is no database; + DatabaseLinkRefusal = the app is
        a database, has a service named or aliased like the database, or there are 20 links already.
        Answers with the database's Project.

        Destructive: it may delete or overwrite something.

        Args:
            link: App project_ids to link.
            unlink: App project_ids to unlink.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        return _convert.link_database_response_from_wire(await self._call(self._wire.link_database, _convert.link_database_request(database_project_id=database_project_id, link=link, unlink=unlink, workspace=workspace or self._workspace)))

    async def run_service_command(
        self,
        project_id: str,
        *,
        service: str = "",
        command: Sequence[str] = (),
        stdin: str = "",
        run_as_user: str = "",
        working_directory: str = "",
        timeout_seconds: int = 0,
        workspace: str = "",
    ) -> RunServiceCommandResponse:
        """Run a command in a service.

        Runs a command in a running service's container, like `docker exec`; returns the exit code and
        the output's end once it exits or the timeout kills it. Over a bound on command, stdin or
        timeout = refused (named). Cannot start = exit 127 or 126, Docker's error in stdout. Untrusted
        output.

        Destructive: it may delete or overwrite something.

        Args:
            command: E.g. ["psql", "-c", "select 1"]; a shell line: ["sh", "-c", "ls | head"].
            stdin: Written to stdin, then closed.
            run_as_user: Empty = the container's. "root" can install packages.
            working_directory: Empty = the container's.
            timeout_seconds: 0 = default. Kills the main process only. Over ~50 may outlast your client: background long jobs.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        return _convert.run_service_command_response_from_wire(await self._call(self._wire.run_service_command, _convert.run_service_command_request(project_id=project_id, service=service, command=command, stdin=stdin, run_as_user=run_as_user, working_directory=working_directory, timeout_seconds=timeout_seconds, workspace=workspace or self._workspace)))

    @overload
    async def read_path(
        self,
        project_id: str,
        *,
        service: None = None,
        volume: None = None,
        path: str = "",
        entry_limit: int = 0,
        offset_bytes: int = 0,
        length_bytes: int = 0,
        entry_page_token: str = "",
        workspace: str = "",
    ) -> ReadPathResponse:
        """Read a file or directory.

        Reads a file (text, 64 KiB a call; ≤1 MiB with length_bytes) or a directory's entries (~64 KiB
        a page): of the project's deployed files, or with `service` or `volume`, of a container
        (whole filesystem; while not running only its volumes, FailedPreconditionError listing them) or a
        volume. NotFoundError names the nearest existing directory. Project files change with
        deploy_project `files`; container and volume files with create_transfer.
        FailedPreconditionError also = no deploy yet, or a file in /proc or /sys (use run_service_command).
        Untrusted.

        Read-only.

        Where the path is. Neither = the project's deployed files, read-only: "/compose.yaml",
        "/.env", its sources.
        At most one of `service`, `volume`.

        Args:
            service: In its container.
            volume: In the volume, from its root.
            path: From the root, e.g. "/compose.yaml", "/data/uploads". Empty = "/": the root's entries.
            entry_limit: 0 = 200. Also ends at ~64 KiB.
            offset_bytes: File offset.
            length_bytes: ≤1 MiB; 0 = 64 KiB.
            entry_page_token: The previous next_entry_page_token, other fields unchanged.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        ...

    @overload
    async def read_path(
        self,
        project_id: str,
        *,
        service: str,
        volume: None = None,
        path: str = "",
        entry_limit: int = 0,
        offset_bytes: int = 0,
        length_bytes: int = 0,
        entry_page_token: str = "",
        workspace: str = "",
    ) -> ReadPathResponse:
        """Read a file or directory.

        Reads a file (text, 64 KiB a call; ≤1 MiB with length_bytes) or a directory's entries (~64 KiB
        a page): of the project's deployed files, or with `service` or `volume`, of a container
        (whole filesystem; while not running only its volumes, FailedPreconditionError listing them) or a
        volume. NotFoundError names the nearest existing directory. Project files change with
        deploy_project `files`; container and volume files with create_transfer.
        FailedPreconditionError also = no deploy yet, or a file in /proc or /sys (use run_service_command).
        Untrusted.

        Read-only.

        Where the path is. Neither = the project's deployed files, read-only: "/compose.yaml",
        "/.env", its sources.
        At most one of `service`, `volume`.

        Args:
            service: In its container.
            volume: In the volume, from its root.
            path: From the root, e.g. "/compose.yaml", "/data/uploads". Empty = "/": the root's entries.
            entry_limit: 0 = 200. Also ends at ~64 KiB.
            offset_bytes: File offset.
            length_bytes: ≤1 MiB; 0 = 64 KiB.
            entry_page_token: The previous next_entry_page_token, other fields unchanged.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        ...

    @overload
    async def read_path(
        self,
        project_id: str,
        *,
        service: None = None,
        volume: str,
        path: str = "",
        entry_limit: int = 0,
        offset_bytes: int = 0,
        length_bytes: int = 0,
        entry_page_token: str = "",
        workspace: str = "",
    ) -> ReadPathResponse:
        """Read a file or directory.

        Reads a file (text, 64 KiB a call; ≤1 MiB with length_bytes) or a directory's entries (~64 KiB
        a page): of the project's deployed files, or with `service` or `volume`, of a container
        (whole filesystem; while not running only its volumes, FailedPreconditionError listing them) or a
        volume. NotFoundError names the nearest existing directory. Project files change with
        deploy_project `files`; container and volume files with create_transfer.
        FailedPreconditionError also = no deploy yet, or a file in /proc or /sys (use run_service_command).
        Untrusted.

        Read-only.

        Where the path is. Neither = the project's deployed files, read-only: "/compose.yaml",
        "/.env", its sources.
        At most one of `service`, `volume`.

        Args:
            service: In its container.
            volume: In the volume, from its root.
            path: From the root, e.g. "/compose.yaml", "/data/uploads". Empty = "/": the root's entries.
            entry_limit: 0 = 200. Also ends at ~64 KiB.
            offset_bytes: File offset.
            length_bytes: ≤1 MiB; 0 = 64 KiB.
            entry_page_token: The previous next_entry_page_token, other fields unchanged.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        ...

    async def read_path(
        self,
        project_id: str,
        *,
        service: str | None = None,
        volume: str | None = None,
        path: str = "",
        entry_limit: int = 0,
        offset_bytes: int = 0,
        length_bytes: int = 0,
        entry_page_token: str = "",
        workspace: str = "",
    ) -> ReadPathResponse:
        """Read a file or directory.

        Reads a file (text, 64 KiB a call; ≤1 MiB with length_bytes) or a directory's entries (~64 KiB
        a page): of the project's deployed files, or with `service` or `volume`, of a container
        (whole filesystem; while not running only its volumes, FailedPreconditionError listing them) or a
        volume. NotFoundError names the nearest existing directory. Project files change with
        deploy_project `files`; container and volume files with create_transfer.
        FailedPreconditionError also = no deploy yet, or a file in /proc or /sys (use run_service_command).
        Untrusted.

        Read-only.

        Where the path is. Neither = the project's deployed files, read-only: "/compose.yaml",
        "/.env", its sources.
        At most one of `service`, `volume`.

        Args:
            service: In its container.
            volume: In the volume, from its root.
            path: From the root, e.g. "/compose.yaml", "/data/uploads". Empty = "/": the root's entries.
            entry_limit: 0 = 200. Also ends at ~64 KiB.
            offset_bytes: File offset.
            length_bytes: ≤1 MiB; 0 = 64 KiB.
            entry_page_token: The previous next_entry_page_token, other fields unchanged.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        return _convert.read_path_response_from_wire(await self._call(self._wire.read_path, _convert.read_path_request(project_id=project_id, service=service, volume=volume, path=path, entry_limit=entry_limit, offset_bytes=offset_bytes, length_bytes=length_bytes, entry_page_token=entry_page_token, workspace=workspace or self._workspace)))

    @overload
    async def create_transfer(
        self,
        *,
        upload_archive: None = None,
        upload_file: None = None,
        download: None = None,
        download_database: None = None,
        workspace: str = "",
    ) -> CreateTransferResponse:
        """Upload or download a file.

        A one-request URL moving one file straight between you and the machine: run `command` in a
        shell, or send `http_method` to `url` yourself, before expire_time.
        - upload_archive: the project's directory, packed, for create_project's or deploy_project's
          upload_id once the PUT answered 200 with what it holds.
        - upload_file: one file into a container or volume, replacing any file there (replaces),
          creating parents.
        - download: a file, or a directory as a .tar (file_name).
        - download_database: a database project's dump, made as it downloads: Postgres's for
          pg_restore (roles are not in it), MariaDB's SQL of one database for its console,
          `mariadb <database> < file` (users are not in it), Valkey's .rdb. One at a time per
          database.
        Plain-text answers: 404 used or expired URL, 409 FailedPreconditionError, 413 archive over 2
        GiB, 422 unsafe archive (a reason per line), 503 UnavailableError, 507 disk full. A failed
        transfer keeps nothing: get a new URL. Errors as read_path; FailedPreconditionError also =
        downloading neither a file nor a directory, uploading onto a non-file, a mount point, /proc
        or /sys, the hostname not yet certified, or a dump of a project that is no database or is
        not running, or of a MariaDB that refuses the machine's sign-in (the message says how to let
        it in again). NotFoundError also = a Postgres or MariaDB database the server lacks (the message
        lists its databases). ResourceExhaustedError = disk full, or too many transfers. UnavailableError =
        Postgres or MariaDB runs but does not answer yet: try again shortly.

        Destructive: it may delete or overwrite something.

        At most one of `upload_archive`, `upload_file`, `download`, `download_database`.

        Args:
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        ...

    @overload
    async def create_transfer(
        self,
        *,
        upload_archive: ArchiveUpload,
        upload_file: None = None,
        download: None = None,
        download_database: None = None,
        workspace: str = "",
    ) -> CreateTransferResponse:
        """Upload or download a file.

        A one-request URL moving one file straight between you and the machine: run `command` in a
        shell, or send `http_method` to `url` yourself, before expire_time.
        - upload_archive: the project's directory, packed, for create_project's or deploy_project's
          upload_id once the PUT answered 200 with what it holds.
        - upload_file: one file into a container or volume, replacing any file there (replaces),
          creating parents.
        - download: a file, or a directory as a .tar (file_name).
        - download_database: a database project's dump, made as it downloads: Postgres's for
          pg_restore (roles are not in it), MariaDB's SQL of one database for its console,
          `mariadb <database> < file` (users are not in it), Valkey's .rdb. One at a time per
          database.
        Plain-text answers: 404 used or expired URL, 409 FailedPreconditionError, 413 archive over 2
        GiB, 422 unsafe archive (a reason per line), 503 UnavailableError, 507 disk full. A failed
        transfer keeps nothing: get a new URL. Errors as read_path; FailedPreconditionError also =
        downloading neither a file nor a directory, uploading onto a non-file, a mount point, /proc
        or /sys, the hostname not yet certified, or a dump of a project that is no database or is
        not running, or of a MariaDB that refuses the machine's sign-in (the message says how to let
        it in again). NotFoundError also = a Postgres or MariaDB database the server lacks (the message
        lists its databases). ResourceExhaustedError = disk full, or too many transfers. UnavailableError =
        Postgres or MariaDB runs but does not answer yet: try again shortly.

        Destructive: it may delete or overwrite something.

        At most one of `upload_archive`, `upload_file`, `download`, `download_database`.

        Args:
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        ...

    @overload
    async def create_transfer(
        self,
        *,
        upload_archive: None = None,
        upload_file: FileUpload,
        download: None = None,
        download_database: None = None,
        workspace: str = "",
    ) -> CreateTransferResponse:
        """Upload or download a file.

        A one-request URL moving one file straight between you and the machine: run `command` in a
        shell, or send `http_method` to `url` yourself, before expire_time.
        - upload_archive: the project's directory, packed, for create_project's or deploy_project's
          upload_id once the PUT answered 200 with what it holds.
        - upload_file: one file into a container or volume, replacing any file there (replaces),
          creating parents.
        - download: a file, or a directory as a .tar (file_name).
        - download_database: a database project's dump, made as it downloads: Postgres's for
          pg_restore (roles are not in it), MariaDB's SQL of one database for its console,
          `mariadb <database> < file` (users are not in it), Valkey's .rdb. One at a time per
          database.
        Plain-text answers: 404 used or expired URL, 409 FailedPreconditionError, 413 archive over 2
        GiB, 422 unsafe archive (a reason per line), 503 UnavailableError, 507 disk full. A failed
        transfer keeps nothing: get a new URL. Errors as read_path; FailedPreconditionError also =
        downloading neither a file nor a directory, uploading onto a non-file, a mount point, /proc
        or /sys, the hostname not yet certified, or a dump of a project that is no database or is
        not running, or of a MariaDB that refuses the machine's sign-in (the message says how to let
        it in again). NotFoundError also = a Postgres or MariaDB database the server lacks (the message
        lists its databases). ResourceExhaustedError = disk full, or too many transfers. UnavailableError =
        Postgres or MariaDB runs but does not answer yet: try again shortly.

        Destructive: it may delete or overwrite something.

        At most one of `upload_archive`, `upload_file`, `download`, `download_database`.

        Args:
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        ...

    @overload
    async def create_transfer(
        self,
        *,
        upload_archive: None = None,
        upload_file: None = None,
        download: PathDownload,
        download_database: None = None,
        workspace: str = "",
    ) -> CreateTransferResponse:
        """Upload or download a file.

        A one-request URL moving one file straight between you and the machine: run `command` in a
        shell, or send `http_method` to `url` yourself, before expire_time.
        - upload_archive: the project's directory, packed, for create_project's or deploy_project's
          upload_id once the PUT answered 200 with what it holds.
        - upload_file: one file into a container or volume, replacing any file there (replaces),
          creating parents.
        - download: a file, or a directory as a .tar (file_name).
        - download_database: a database project's dump, made as it downloads: Postgres's for
          pg_restore (roles are not in it), MariaDB's SQL of one database for its console,
          `mariadb <database> < file` (users are not in it), Valkey's .rdb. One at a time per
          database.
        Plain-text answers: 404 used or expired URL, 409 FailedPreconditionError, 413 archive over 2
        GiB, 422 unsafe archive (a reason per line), 503 UnavailableError, 507 disk full. A failed
        transfer keeps nothing: get a new URL. Errors as read_path; FailedPreconditionError also =
        downloading neither a file nor a directory, uploading onto a non-file, a mount point, /proc
        or /sys, the hostname not yet certified, or a dump of a project that is no database or is
        not running, or of a MariaDB that refuses the machine's sign-in (the message says how to let
        it in again). NotFoundError also = a Postgres or MariaDB database the server lacks (the message
        lists its databases). ResourceExhaustedError = disk full, or too many transfers. UnavailableError =
        Postgres or MariaDB runs but does not answer yet: try again shortly.

        Destructive: it may delete or overwrite something.

        At most one of `upload_archive`, `upload_file`, `download`, `download_database`.

        Args:
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        ...

    @overload
    async def create_transfer(
        self,
        *,
        upload_archive: None = None,
        upload_file: None = None,
        download: None = None,
        download_database: DatabaseDump,
        workspace: str = "",
    ) -> CreateTransferResponse:
        """Upload or download a file.

        A one-request URL moving one file straight between you and the machine: run `command` in a
        shell, or send `http_method` to `url` yourself, before expire_time.
        - upload_archive: the project's directory, packed, for create_project's or deploy_project's
          upload_id once the PUT answered 200 with what it holds.
        - upload_file: one file into a container or volume, replacing any file there (replaces),
          creating parents.
        - download: a file, or a directory as a .tar (file_name).
        - download_database: a database project's dump, made as it downloads: Postgres's for
          pg_restore (roles are not in it), MariaDB's SQL of one database for its console,
          `mariadb <database> < file` (users are not in it), Valkey's .rdb. One at a time per
          database.
        Plain-text answers: 404 used or expired URL, 409 FailedPreconditionError, 413 archive over 2
        GiB, 422 unsafe archive (a reason per line), 503 UnavailableError, 507 disk full. A failed
        transfer keeps nothing: get a new URL. Errors as read_path; FailedPreconditionError also =
        downloading neither a file nor a directory, uploading onto a non-file, a mount point, /proc
        or /sys, the hostname not yet certified, or a dump of a project that is no database or is
        not running, or of a MariaDB that refuses the machine's sign-in (the message says how to let
        it in again). NotFoundError also = a Postgres or MariaDB database the server lacks (the message
        lists its databases). ResourceExhaustedError = disk full, or too many transfers. UnavailableError =
        Postgres or MariaDB runs but does not answer yet: try again shortly.

        Destructive: it may delete or overwrite something.

        At most one of `upload_archive`, `upload_file`, `download`, `download_database`.

        Args:
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        ...

    async def create_transfer(
        self,
        *,
        upload_archive: ArchiveUpload | None = None,
        upload_file: FileUpload | None = None,
        download: PathDownload | None = None,
        download_database: DatabaseDump | None = None,
        workspace: str = "",
    ) -> CreateTransferResponse:
        """Upload or download a file.

        A one-request URL moving one file straight between you and the machine: run `command` in a
        shell, or send `http_method` to `url` yourself, before expire_time.
        - upload_archive: the project's directory, packed, for create_project's or deploy_project's
          upload_id once the PUT answered 200 with what it holds.
        - upload_file: one file into a container or volume, replacing any file there (replaces),
          creating parents.
        - download: a file, or a directory as a .tar (file_name).
        - download_database: a database project's dump, made as it downloads: Postgres's for
          pg_restore (roles are not in it), MariaDB's SQL of one database for its console,
          `mariadb <database> < file` (users are not in it), Valkey's .rdb. One at a time per
          database.
        Plain-text answers: 404 used or expired URL, 409 FailedPreconditionError, 413 archive over 2
        GiB, 422 unsafe archive (a reason per line), 503 UnavailableError, 507 disk full. A failed
        transfer keeps nothing: get a new URL. Errors as read_path; FailedPreconditionError also =
        downloading neither a file nor a directory, uploading onto a non-file, a mount point, /proc
        or /sys, the hostname not yet certified, or a dump of a project that is no database or is
        not running, or of a MariaDB that refuses the machine's sign-in (the message says how to let
        it in again). NotFoundError also = a Postgres or MariaDB database the server lacks (the message
        lists its databases). ResourceExhaustedError = disk full, or too many transfers. UnavailableError =
        Postgres or MariaDB runs but does not answer yet: try again shortly.

        Destructive: it may delete or overwrite something.

        At most one of `upload_archive`, `upload_file`, `download`, `download_database`.

        Args:
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        return _convert.create_transfer_response_from_wire(await self._call(self._wire.create_transfer, _convert.create_transfer_request(upload_archive=upload_archive, upload_file=upload_file, download=download, download_database=download_database, workspace=workspace or self._workspace)))

    def watch_operation(
        self,
        project_id: str,
        *,
        operation_id: str = "",
        workspace: str = "",
    ) -> AsyncGenerator[WatchOperationResponse, None]:
        """Watch an operation, as a stream.

        Streams an operation's log from its start, then follows it; the last message is the
        finished operation. Without a stream: get_operation.

        Read it with `async for`: the call is made when the loop starts, and each response comes as the
        API sends it. A stream that fails raises its PethostError from the loop, once; one that ends by
        itself just ends the loop. Leaving the loop ends the call, as asyncio then closes the generator,
        and so does cancelling its task; where a variable holds the generator, awaiting its `aclose()`
        ends the call.

            async for response in pethost.watch_operation("..."):
                ...

        Args:
            operation_id: Empty = the latest.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        return self._stream(self._streams.watch_operation, _convert.watch_operation_request(project_id=project_id, operation_id=operation_id, workspace=workspace or self._workspace), _convert.watch_operation_response_from_wire)

    def tail_container_logs(
        self,
        project_id: str,
        *,
        filter: ContainerLogFilter | None = None,
        after_cursor: str = "",
        workspace: str = "",
    ) -> AsyncGenerator[TailContainerLogsResponse, None]:
        """Follow container logs, as a stream.

        Streams container output after a cursor, then new lines as they are written. OutOfRangeError =
        the machine no longer keeps the cursor's line, so lines after it may be gone too: start over
        with query_container_logs and tail after its tail_cursor. Without a stream: query_container_logs.

        Read it with `async for`: the call is made when the loop starts, and each response comes as the
        API sends it. A stream that fails raises its PethostError from the loop, once; one that ends by
        itself just ends the loop. Leaving the loop ends the call, as asyncio then closes the generator,
        and so does cancelling its task; where a variable holds the generator, awaiting its `aclose()`
        ends the call.

            async for response in pethost.tail_container_logs("..."):
                ...

        Args:
            after_cursor: Empty = only lines written from now on.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        return self._stream(self._streams.tail_container_logs, _convert.tail_container_logs_request(project_id=project_id, filter=filter, after_cursor=after_cursor, workspace=workspace or self._workspace), _convert.tail_container_logs_response_from_wire)

    def tail_http_traffic(
        self,
        project_id: str,
        *,
        filter: HttpTrafficFilter | None = None,
        after_sequence: int = 0,
        workspace: str = "",
    ) -> AsyncGenerator[TailHttpTrafficResponse, None]:
        """Follow HTTP traffic, as a stream.

        Streams HTTP requests after a sequence number, then new ones as they finish. Without a
        stream: query_http_traffic.

        Read it with `async for`: the call is made when the loop starts, and each response comes as the
        API sends it. A stream that fails raises its PethostError from the loop, once; one that ends by
        itself just ends the loop. Leaving the loop ends the call, as asyncio then closes the generator,
        and so does cancelling its task; where a variable holds the generator, awaiting its `aclose()`
        ends the call.

            async for response in pethost.tail_http_traffic("..."):
                ...

        Args:
            after_sequence: 0 = only requests from now on.
            workspace: The workspace: its id or name (list_workspaces). Omit when the account has one.
        """
        return self._stream(self._streams.tail_http_traffic, _convert.tail_http_traffic_request(project_id=project_id, filter=filter, after_sequence=after_sequence, workspace=workspace or self._workspace), _convert.tail_http_traffic_response_from_wire)

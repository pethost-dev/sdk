"""The API's messages and enums. Generated from v1/panel.proto: do not edit."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from datetime import datetime
from typing import Any, final, overload

from ._runtime import OpenEnum
from ._runtime import one_of as _one_of


class WorkspaceStatus(OpenEnum):
    """
    Attributes:
        READY: Its machine answers calls.
        BEING_PREPARED: Paid, and its machine is being prepared: Pethost emails the person when it is ready. A call
            that names it is FailedPreconditionError + NoMachine until then.
    """

    UNSPECIFIED = 0

    READY = 1
    """Its machine answers calls."""

    BEING_PREPARED = 2
    """Paid, and its machine is being prepared: Pethost emails the person when it is ready. A call
    that names it is FailedPreconditionError + NoMachine until then.
    """


class WorkspaceRole(OpenEnum):
    """
    Attributes:
        OWNER: Pays for it, and may do everything in it.
    """

    UNSPECIFIED = 0

    OWNER = 1
    """Pays for it, and may do everything in it."""


class AlertChannelKind(OpenEnum):
    """
    Attributes:
        EMAIL: The account's email.
        TELEGRAM: A Telegram chat or group.
        SLACK: A Slack channel.
    """

    UNSPECIFIED = 0

    EMAIL = 1
    """The account's email."""

    TELEGRAM = 2
    """A Telegram chat or group."""

    SLACK = 3
    """A Slack channel."""


class MachineSessionKind(OpenEnum):
    """
    Attributes:
        WEB_TERMINAL: The web panel's terminal.
        SSH_TERMINAL: A program in a terminal, such as `ssh`'s shell.
        SSH_COMMAND: A program without a terminal, such as `ssh ... <command>` or rsync.
        SFTP: scp, sftp or sshfs.
        TUNNEL: One connection of an `ssh -L` tunnel to `port`.
        DATABASE_CLIENT: The web panel's client of a database.
    """

    UNSPECIFIED = 0

    WEB_TERMINAL = 1
    """The web panel's terminal."""

    SSH_TERMINAL = 2
    """A program in a terminal, such as `ssh`'s shell."""

    SSH_COMMAND = 3
    """A program without a terminal, such as `ssh ... <command>` or rsync."""

    SFTP = 4
    """scp, sftp or sshfs."""

    TUNNEL = 5
    """One connection of an `ssh -L` tunnel to `port`."""

    DATABASE_CLIENT = 6
    """The web panel's client of a database."""


class ProjectProblemKind(OpenEnum):
    """
    Attributes:
        DEPLOY_FAILED: The latest deploy failed. Its operation says why, and with made_current whether its files
            were applied (then some containers may run the old configuration).
        SERVICE_UNHEALTHY: Running; its healthcheck fails.
        SERVICE_RESTARTING: Docker is restarting it, or it runs and Docker restarted it recently: likely a crash
            loop.
        SERVICE_OUT_OF_MEMORY: Its last run was killed for exceeding its memory, or a process of it was since it started.
            A loop whose runs last 10 s or more shows as RESTARTING: Docker forgets the kill when it
            starts it again.
        BACKUP_FAILED: The latest backup failed; its operation says why.
        DEPLOY_CANCELLED: The latest deploy was cancelled; its operation says, with made_current, whether its files
            were applied.
        SERVICE_EXITED: It exited on its own with a non-zero code (Service.exit_code) and stays down: its restart
            policy does not restart it. A service a person stopped is no problem.
        RESTORE_FAILED: A restore failed or was cancelled, or a machine restart cut it short, and its harm remains:
            services it stopped are still stopped (starting them ends it); unless a restore that
            succeeded since replaced them, its volumes may be partly restored, and its operation's
            undo_snapshot_id holds them as they were. Or it brought a
            deleted project back, and no deploy has replaced it. The newest such restore counts; one
            that changed nothing does not.
        AUTO_DEPLOY_REFUSED: Auto-deploy is on, and the machine refused the commit it last tried, the branch's newest
            then, which the files are not; the message says why. Each commit is tried once: fix it and
            push, or deploy_project with newest_commit, whose refusal gives the violations.
        SERVICE_PORT_CLOSED: It runs and does not listen on the port a route sends to (or only at 127.0.0.1, which the
            proxy cannot reach): the route answers 502. The message names the ports it does listen on
            (Service.listening_ports): change the route's port with deploy_project(x_pethost=), or the app.
        SITE_DOWN: A site check (Project.alerts) failed 3 times in a row; service: the one its route sends to.
        HTTP_ERRORS: A traffic rule on 5xx holds.
        HTTP_SLOW: A traffic rule on p95 holds.
        DATABASE_SETUP: A database the machine has not set up for 2 minutes since it started, or whose apps' user is
            gone: the message says the engine's error.
    """

    UNSPECIFIED = 0

    DEPLOY_FAILED = 1
    """The latest deploy failed. Its operation says why, and with made_current whether its files
    were applied (then some containers may run the old configuration).
    """

    SERVICE_UNHEALTHY = 2
    """Running; its healthcheck fails."""

    SERVICE_RESTARTING = 3
    """Docker is restarting it, or it runs and Docker restarted it recently: likely a crash
    loop.
    """

    SERVICE_OUT_OF_MEMORY = 4
    """Its last run was killed for exceeding its memory, or a process of it was since it started.
    A loop whose runs last 10 s or more shows as RESTARTING: Docker forgets the kill when it
    starts it again.
    """

    BACKUP_FAILED = 5
    """The latest backup failed; its operation says why."""

    DEPLOY_CANCELLED = 6
    """The latest deploy was cancelled; its operation says, with made_current, whether its files
    were applied.
    """

    SERVICE_EXITED = 7
    """It exited on its own with a non-zero code (Service.exit_code) and stays down: its restart
    policy does not restart it. A service a person stopped is no problem.
    """

    RESTORE_FAILED = 8
    """A restore failed or was cancelled, or a machine restart cut it short, and its harm remains:
    services it stopped are still stopped (starting them ends it); unless a restore that
    succeeded since replaced them, its volumes may be partly restored, and its operation's
    undo_snapshot_id holds them as they were. Or it brought a
    deleted project back, and no deploy has replaced it. The newest such restore counts; one
    that changed nothing does not.
    """

    AUTO_DEPLOY_REFUSED = 9
    """Auto-deploy is on, and the machine refused the commit it last tried, the branch's newest
    then, which the files are not; the message says why. Each commit is tried once: fix it and
    push, or deploy_project with newest_commit, whose refusal gives the violations.
    """

    SERVICE_PORT_CLOSED = 10
    """It runs and does not listen on the port a route sends to (or only at 127.0.0.1, which the
    proxy cannot reach): the route answers 502. The message names the ports it does listen on
    (Service.listening_ports): change the route's port with deploy_project(x_pethost=), or the app.
    """

    SITE_DOWN = 11
    """A site check (Project.alerts) failed 3 times in a row; service: the one its route sends to."""

    HTTP_ERRORS = 12
    """A traffic rule on 5xx holds."""

    HTTP_SLOW = 13
    """A traffic rule on p95 holds."""

    DATABASE_SETUP = 14
    """A database the machine has not set up for 2 minutes since it started, or whose apps' user is
    gone: the message says the engine's error.
    """


class ServicesActionKind(OpenEnum):
    UNSPECIFIED = 0

    START = 1

    STOP = 2

    RESTART = 3


class ServiceState(OpenEnum):
    """
    Attributes:
        NOT_CREATED: Declared; no container yet.
        STARTING: Starting, or created while an operation that starts containers runs (deploy,
            recreate_service, restore); its healthcheck has not passed yet.
        RUNNING: Running, without a healthcheck.
        HEALTHY: Running; its healthcheck passes.
        UNHEALTHY: Running; its healthcheck fails.
        RESTARTING: Exited and Docker is restarting it.
        STOPPED: Not running: stopped by stop_services or a restore, never started, paused or dead.
        EXITED: Not running: it exited on its own (see exit_code; 0 = a job that finished).
    """

    UNSPECIFIED = 0

    NOT_CREATED = 1
    """Declared; no container yet."""

    STARTING = 2
    """Starting, or created while an operation that starts containers runs (deploy,
    recreate_service, restore); its healthcheck has not passed yet.
    """

    RUNNING = 3
    """Running, without a healthcheck."""

    HEALTHY = 4
    """Running; its healthcheck passes."""

    UNHEALTHY = 5
    """Running; its healthcheck fails."""

    RESTARTING = 6
    """Exited and Docker is restarting it."""

    STOPPED = 7
    """Not running: stopped by stop_services or a restore, never started, paused or dead."""

    EXITED = 8
    """Not running: it exited on its own (see exit_code; 0 = a job that finished)."""


class RestartPolicy(OpenEnum):
    """Docker's restart policies: what happens when the process exits, and when the machine starts.

    Attributes:
        NO: Never restarted.
        ON_FAILURE: Restarted when it exits non-zero. When the machine or Docker restarts it comes back unless it
            exited 0 (a finished job), so one stopped with stop_services comes back too. The default when
            compose.yaml sets none.
        UNLESS_STOPPED: Always restarted, unless stopped with run_project_action(stop_services=).
    """

    UNSPECIFIED = 0

    NO = 1
    """Never restarted."""

    ON_FAILURE = 2
    """Restarted when it exits non-zero. When the machine or Docker restarts it comes back unless it
    exited 0 (a finished job), so one stopped with stop_services comes back too. The default when
    compose.yaml sets none.
    """

    UNLESS_STOPPED = 3
    """Always restarted, unless stopped with run_project_action(stop_services=)."""

    ALWAYS = 4


class HealthStatus(OpenEnum):
    UNSPECIFIED = 0

    STARTING = 1

    HEALTHY = 2

    UNHEALTHY = 3


class CertificateSource(OpenEnum):
    """
    Attributes:
        NONE: No certificate will come: plain HTTP only. As when Machine.acme_enabled is off, or for an IP
            address or another name Let's Encrypt does not issue for.
        INSTALLED: A certificate installed on the machine covers it.
        AUTOMATIC: From Let's Encrypt, renewed automatically.
    """

    UNSPECIFIED = 0

    NONE = 1
    """No certificate will come: plain HTTP only. As when Machine.acme_enabled is off, or for an IP
    address or another name Let's Encrypt does not issue for.
    """

    INSTALLED = 2
    """A certificate installed on the machine covers it."""

    AUTOMATIC = 3
    """From Let's Encrypt, renewed automatically."""


class OperationKind(OpenEnum):
    """
    Attributes:
        MOVE: move_project's, of the project it moves, in both workspaces. Its operation_id is the move's,
            which get_operation and watch_operation answer in either, also with the project_id of a database
            the move holds.
    """

    UNSPECIFIED = 0

    DEPLOY = 1

    RECREATE_SERVICE = 2

    BACKUP = 3

    RESTORE = 4

    DELETE = 5

    MOVE = 6
    """move_project's, of the project it moves, in both workspaces. Its operation_id is the move's,
    which get_operation and watch_operation answer in either, also with the project_id of a database
    the move holds.
    """


class OperationStatus(OpenEnum):
    UNSPECIFIED = 0

    IN_PROGRESS = 1

    SUCCEEDED = 2

    FAILED = 3

    CANCELLED = 4


class DeployFailureReason(OpenEnum):
    """
    Attributes:
        IMAGE_PULL_FAILED: A wrong name or tag, or a private image.
        CONTAINER_START_FAILED: E.g. the command does not exist.
        INTERNAL: Includes a machine restart during the operation.
        PORT_UNAVAILABLE: A `ports:` machine port is taken.
        CONTAINER_EXITED: Exited, or kept restarting, after starting.
        UNCOVERED_IMAGE_VOLUME: The image declares a VOLUME no mount covers: it would never be backed up. Mount a named
            volume there.
        BUILD_MEMORY_UNAVAILABLE: The running projects leave too little memory for a build; the message says how much.
        DATABASE_USER_FAILED: Its user of its own in a linked database (DatabaseLinkRequest.own_user) could not be made:
            the database does not run or answer, or refused; the message says which. Start it, then
            deploy again.
    """

    UNSPECIFIED = 0

    IMAGE_PULL_FAILED = 1
    """A wrong name or tag, or a private image."""

    IMAGE_BUILD_FAILED = 2

    CONTAINER_START_FAILED = 3
    """E.g. the command does not exist."""

    DISK_FULL = 4

    INTERNAL = 5
    """Includes a machine restart during the operation."""

    PORT_UNAVAILABLE = 6
    """A `ports:` machine port is taken."""

    CONTAINER_EXITED = 7
    """Exited, or kept restarting, after starting."""

    CONTAINER_UNHEALTHY = 8

    TIMED_OUT = 9

    UNCOVERED_IMAGE_VOLUME = 10
    """The image declares a VOLUME no mount covers: it would never be backed up. Mount a named
    volume there.
    """

    BUILD_MEMORY_UNAVAILABLE = 11
    """The running projects leave too little memory for a build; the message says how much."""

    DATABASE_USER_FAILED = 12
    """Its user of its own in a linked database (DatabaseLinkRequest.own_user) could not be made:
    the database does not run or answer, or refused; the message says which. Start it, then
    deploy again.
    """


class DatabaseEngine(OpenEnum):
    """
    Attributes:
        MARIADB: MySQL's protocol: for an app that asks for MySQL or MariaDB.
    """

    UNSPECIFIED = 0

    POSTGRES = 1

    VALKEY = 2

    MARIADB = 3
    """MySQL's protocol: for an app that asks for MySQL or MariaDB."""


class TrafficMetric(OpenEnum):
    """
    Attributes:
        SERVER_ERRORS: 5xx responses in the window.
        SERVER_ERROR_PERCENT: 5xx, of the window's requests (WebSockets too).
    """

    UNSPECIFIED = 0

    SERVER_ERRORS = 1
    """5xx responses in the window."""

    SERVER_ERROR_PERCENT = 2
    """5xx, of the window's requests (WebSockets too)."""

    LATENCY_P95_MS = 3


class AlertStatus(OpenEnum):
    """
    Attributes:
        PENDING: It holds or cleared, not confirmed yet.
        FIRING: An incident is open.
        PAUSED: Not checked now: a deploy or restore runs or just ended, the project is stopped, or no route
            has the check's host.
        NO_DATA: Not evaluated yet, or too few requests.
    """

    UNSPECIFIED = 0

    OK = 1

    PENDING = 2
    """It holds or cleared, not confirmed yet."""

    FIRING = 3
    """An incident is open."""

    PAUSED = 4
    """Not checked now: a deploy or restore runs or just ended, the project is stopped, or no route
    has the check's host.
    """

    NO_DATA = 5
    """Not evaluated yet, or too few requests."""


class IncidentQuietReason(OpenEnum):
    """
    Attributes:
        UNSPECIFIED: Told.
        FIRST_EVALUATION: Already so when the machine first watched it, as after the update that brought alerts.
        MANUAL_DEPLOY: A deploy someone ran failed: they watch it.
    """

    UNSPECIFIED = 0
    """Told."""

    MUTED = 1

    OFF = 2

    FIRST_EVALUATION = 3
    """Already so when the machine first watched it, as after the update that brought alerts."""

    MANUAL_DEPLOY = 4
    """A deploy someone ran failed: they watch it."""


class OutputStream(OpenEnum):
    UNSPECIFIED = 0

    STDOUT = 1

    STDERR = 2


class FileType(OpenEnum):
    """
    Attributes:
        OTHER: A device, socket or FIFO.
    """

    UNSPECIFIED = 0

    FILE = 1

    DIRECTORY = 2

    SYMLINK = 3

    OTHER = 4
    """A device, socket or FIFO."""


class FileLocation(OpenEnum):
    """Where a path of a service's container lies, which says whether it lasts.

    Attributes:
        CONTAINER: The container's own files, its image and what it wrote outside volumes, and its scratch
            space (an anonymous volume, a tmpfs): lost when it is recreated.
        VOLUME: A named volume (ReadPathResponse.volume): kept across deploys and backed up.
        PROJECT_FILES: The project's files, mounted read-only from its source as deployed: change them with
            deploy_project.
    """

    UNSPECIFIED = 0

    CONTAINER = 1
    """The container's own files, its image and what it wrote outside volumes, and its scratch
    space (an anonymous volume, a tmpfs): lost when it is recreated.
    """

    VOLUME = 2
    """A named volume (ReadPathResponse.volume): kept across deploys and backed up."""

    PROJECT_FILES = 3
    """The project's files, mounted read-only from its source as deployed: change them with
    deploy_project.
    """


class DatabaseLinkRefusalReason(OpenEnum):
    """
    Attributes:
        APP_IS_DATABASE: It is a database itself.
        SERVICE_NAME_TAKEN: A service of it is named or aliased like the database, whose host it would hide: rename
            the service or its alias.
        TOO_MANY_LINKS: The database has 20: unlink one first.
        ONE_USER: own_user for a database whose engine has one user (DatabaseEngineOffer.own_users false): Valkey.
        USER_NAME_RESERVED: own_user for a project whose id the database's engine or the machine keeps as a user or a
            database of its own, as `app` (the message names it): give it another id.
    """

    UNSPECIFIED = 0

    APP_IS_DATABASE = 1
    """It is a database itself."""

    SERVICE_NAME_TAKEN = 2
    """A service of it is named or aliased like the database, whose host it would hide: rename
    the service or its alias.
    """

    TOO_MANY_LINKS = 3
    """The database has 20: unlink one first."""

    ONE_USER = 4
    """own_user for a database whose engine has one user (DatabaseEngineOffer.own_users false): Valkey."""

    USER_NAME_RESERVED = 5
    """own_user for a project whose id the database's engine or the machine keeps as a user or a
    database of its own, as `app` (the message names it): give it another id.
    """


class DatabaseSizeRefusalReason(OpenEnum):
    """
    Attributes:
        DATA_TOO_LARGE: A Valkey whose data is more than the size keeps: take a larger size, or delete data first.
        DATA_UNREAD: A Valkey that does not answer now, asked to shrink: how much it holds is unknown, so try
            again once it runs. A larger size is never refused so: a Valkey its limit keeps stopping can
            be given more.
        VOLUME_MOVED: Its data is in another volume (`volume`) than `data`, which the file the size writes keeps
            it in, so the database would start without it: change the size in its compose.yaml instead.
    """

    UNSPECIFIED = 0

    DATA_TOO_LARGE = 1
    """A Valkey whose data is more than the size keeps: take a larger size, or delete data first."""

    DATA_UNREAD = 2
    """A Valkey that does not answer now, asked to shrink: how much it holds is unknown, so try
    again once it runs. A larger size is never refused so: a Valkey its limit keeps stopping can
    be given more.
    """

    VOLUME_MOVED = 3
    """Its data is in another volume (`volume`) than `data`, which the file the size writes keeps
    it in, so the database would start without it: change the size in its compose.yaml instead.
    """


class NoMachineReason(OpenEnum):
    """
    Attributes:
        NO_PLAN: The person has not chosen and paid for a plan: they do it at url.
        BEING_PREPARED: The plan is paid and a machine is being prepared for the workspace: Pethost emails the
            person when it is ready. Call again later.
    """

    UNSPECIFIED = 0

    NO_PLAN = 1
    """The person has not chosen and paid for a plan: they do it at url."""

    BEING_PREPARED = 2
    """The plan is paid and a machine is being prepared for the workspace: Pethost emails the
    person when it is ready. Call again later.
    """


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class ListWorkspacesResponse:
    """
    Attributes:
        workspaces: By name.
        next_page_token: Empty = the last page.
        total: Workspaces in all, on every page.
        holding_project: With project_id: the workspaces that have a project of that id, by workspace_id. Empty =
            none of those that answered (see incomplete).
        incomplete: True = a machine did not answer in time: its free figures and project count are absent, and
            holding_project may lack it.
    """

    workspaces: Sequence[Workspace] = ()
    """By name."""

    next_page_token: str = ""
    """Empty = the last page."""

    total: int = 0
    """Workspaces in all, on every page."""

    holding_project: Sequence[str] = ()
    """With project_id: the workspaces that have a project of that id, by workspace_id. Empty =
    none of those that answered (see incomplete).
    """

    incomplete: bool = False
    """True = a machine did not answer in time: its free figures and project count are absent, and
    holding_project may lack it.
    """

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.list_workspaces_response_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListWorkspacesResponse:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.list_workspaces_response_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class Workspace:
    """What one plan buys: a machine of the plan's size, its apps domain and its backups, and the
    projects on it. A call names it as `workspace`, by workspace_id or name.

    Attributes:
        workspace_id: 8 characters of a-z and 2-7, e.g. "k7f3q2xy": what to keep, since it never changes and is
            never another workspace's.
        name: The person's, e.g. "Personal": unique among their workspaces, in any case, and they may
            change it.
        location: Where its machine runs, e.g. "Europe".
        plan: Its plan's name, e.g. "Starter".
        cpu_total_cores: The plan's.
        memory_total_bytes: The plan's, as Machine.memory_total_bytes.
        memory_free_bytes: What the projects leave of memory_total_bytes, in its machine's latest sample. Absent = not
            known: BEING_PREPARED, or the machine did not answer in time.
        disk_total_bytes: The plan's, as Machine.disk_total_bytes.
        disk_free_bytes: Likewise. Absent as memory_free_bytes.
        project_count: Absent as memory_free_bytes.
        hostname: Its machine's name, as Machine.hostname: SSH, transfers, and where a domain of the person's
            own points (CNAME). Empty while BEING_PREPARED.
        apps_domain: As Machine.apps_domain. Empty = none.
        end_time: When it ends: the person removed it, and it works until then, its projects with it. Absent
            = it is not ending.
        role: The caller's.
    """

    workspace_id: str = ""
    """8 characters of a-z and 2-7, e.g. "k7f3q2xy": what to keep, since it never changes and is
    never another workspace's.
    """

    name: str = ""
    """The person's, e.g. "Personal": unique among their workspaces, in any case, and they may
    change it.
    """

    status: WorkspaceStatus = WorkspaceStatus.UNSPECIFIED

    location: str = ""
    """Where its machine runs, e.g. "Europe"."""

    plan: str = ""
    """Its plan's name, e.g. "Starter"."""

    cpu_total_cores: float = 0.0
    """The plan's."""

    memory_total_bytes: int = 0
    """The plan's, as Machine.memory_total_bytes."""

    memory_free_bytes: int | None = None
    """What the projects leave of memory_total_bytes, in its machine's latest sample. Absent = not
    known: BEING_PREPARED, or the machine did not answer in time.
    """

    disk_total_bytes: int = 0
    """The plan's, as Machine.disk_total_bytes."""

    disk_free_bytes: int | None = None
    """Likewise. Absent as memory_free_bytes."""

    project_count: int | None = None
    """Absent as memory_free_bytes."""

    hostname: str = ""
    """Its machine's name, as Machine.hostname: SSH, transfers, and where a domain of the person's
    own points (CNAME). Empty while BEING_PREPARED.
    """

    apps_domain: str = ""
    """As Machine.apps_domain. Empty = none."""

    end_time: datetime | None = None
    """When it ends: the person removed it, and it works until then, its projects with it. Absent
    = it is not ending.
    """

    role: WorkspaceRole = WorkspaceRole.UNSPECIFIED
    """The caller's."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.workspace_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Workspace:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.workspace_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class GetMachineResponse:
    """
    Attributes:
        projects: By project_id.
        deleted_projects: Projects no longer on the machine whose snapshots remain, the most recently backed up first;
            restore one with run_project_action(restore_snapshot=) and its project_id. Current after the
            machine's own backups and deletes; changes made to the backup repository elsewhere show
            later. Not known while Machine.snapshot_list_time is absent.
        workspace: The workspace whose machine this is.
    """

    machine: Machine | None = None

    projects: Sequence[ProjectSummary] = ()
    """By project_id."""

    deleted_projects: Sequence[DeletedProject] = ()
    """Projects no longer on the machine whose snapshots remain, the most recently backed up first;
    restore one with run_project_action(restore_snapshot=) and its project_id. Current after the
    machine's own backups and deletes; changes made to the backup repository elsewhere show
    later. Not known while Machine.snapshot_list_time is absent.
    """

    github: GithubConnection | None = None

    workspace: Workspace | None = None
    """The workspace whose machine this is."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.get_machine_response_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetMachineResponse:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.get_machine_response_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class Machine:
    """
    Attributes:
        name: Its plan's name, e.g. "Starter".
        location: Where it runs, e.g. "Europe". Empty = not known.
        sample_time: When the figures below were read.
        cpu_used_cores: By projects and builds.
        memory_used_bytes: Without page cache, as `docker stats` counts.
        memory_total_bytes: The machine's, less a reserve for the system.
        disk_used_bytes: The projects' disk. The operating system has its own partition outside it, and the
            machine's own files are left out: a new machine uses 0.
        hostname: The machine's name: what the person's own domains point at (a CNAME), and where they log in
            to a service's container (Service.ssh_command). create_transfer's URLs are on it as well, and
            no route can take it.
        hostname_is_address: True = hostname is an IP address, not a name (a test machine's): no DNS record can point at
            it by name (a CNAME), so a domain must resolve to that address itself.
        ssh_host_key_fingerprint: "SHA256:...", to check on the first connection.
        ssh_keys: The person's public keys: each logs in to every container. Empty = none yet: nobody can
            log in until run_machine_action(add_ssh_key=) adds one.
        backups_enabled: True = every project is backed up nightly, and on demand. False, always written = nothing is
            backed up: there are no snapshots, and a deleted project or volume is gone for good.
        snapshot_list_time: When the machine last read the backup repository's list of snapshots whole. Absent = not
            yet (snapshot_list_failure_message says why, once a read failed), or backups are off:
            snapshot counts, Volume.last_backup_time, Project.snapshots and GetMachineResponse.deleted_projects
            are then not known, rather than none.
        snapshot_list_failure_message: Why the machine could not read that list, while backups are on and snapshot_list_time is
            absent: the backup repository's error, e.g. a wrong password or a host that does not answer.
            The machine keeps trying. Empty = no read has failed, or the list is known, or backups are
            off.
        backup_retention_hours: Snapshots are pruned once they are this many hours older than their project's newest.
            0 = kept forever: nothing deletes them.
        acme_enabled: True = a host that no certificate installed on the machine covers gets one from Let's Encrypt
            once it resolves to the machine. False, always written = such a host serves plain HTTP only.
        apps_domain: The person's domain on Pethost, e.g. "sam.pethost.app": theirs alone, so "my domain" or "my
            Pethost domain" means this one unless they name another. A route's host
            `<name>.<apps_domain>`, or apps_domain itself, works at once over HTTPS, with no DNS record
            to make, and a web port a project publishes gets such a host by itself (create_project). Only
            the person changes it, in the panel's settings. Empty = there is none: every host is a domain
            the person owns, and published ports all open on the machine.
        restart_required_time: When an update started to need a machine restart. Absent = none is needed.
        scheduled_restart_time: When run_machine_action(restart_machine=) will restart it; later while what it waits for is still
            going on (RestartMachineAction.interrupt_operations). Absent = not scheduled.
        sessions: What people have open in the containers now, oldest first: at most 100, the most the machine
            holds at once.
        alert_channels: Where Pethost tells the person of incidents: the account's channels that are on, email first,
            then the oldest. The person sets them in the panel's Settings → Alerts; no tool does. Empty =
            alerts reach nobody.
        database_engines: The databases the machine makes (create_database), one per engine, with the sizes they may
            take (run_project_action(set_database_size=)).
        memory_limits_bytes: The sum of every service's `mem_limit`. Limits, not a reservation: they may add up to more
            than memory_total_bytes. What the projects use is memory_used_bytes.
    """

    name: str = ""
    """Its plan's name, e.g. "Starter"."""

    location: str = ""
    """Where it runs, e.g. "Europe". Empty = not known."""

    sample_time: datetime | None = None
    """When the figures below were read."""

    cpu_used_cores: float = 0.0
    """By projects and builds."""

    cpu_total_cores: float = 0.0

    memory_used_bytes: int = 0
    """Without page cache, as `docker stats` counts."""

    memory_total_bytes: int = 0
    """The machine's, less a reserve for the system."""

    disk_used_bytes: int = 0
    """The projects' disk. The operating system has its own partition outside it, and the
    machine's own files are left out: a new machine uses 0.
    """

    disk_total_bytes: int = 0

    disk_usage: DiskUsage | None = None

    hostname: str = ""
    """The machine's name: what the person's own domains point at (a CNAME), and where they log in
    to a service's container (Service.ssh_command). create_transfer's URLs are on it as well, and
    no route can take it.
    """

    hostname_is_address: bool = False
    """True = hostname is an IP address, not a name (a test machine's): no DNS record can point at
    it by name (a CNAME), so a domain must resolve to that address itself.
    """

    ssh_host_key_fingerprint: str = ""
    """"SHA256:...", to check on the first connection."""

    ssh_keys: Sequence[SshKey] = ()
    """The person's public keys: each logs in to every container. Empty = none yet: nobody can
    log in until run_machine_action(add_ssh_key=) adds one.
    """

    backups_enabled: bool = False
    """True = every project is backed up nightly, and on demand. False, always written = nothing is
    backed up: there are no snapshots, and a deleted project or volume is gone for good.
    """

    snapshot_list_time: datetime | None = None
    """When the machine last read the backup repository's list of snapshots whole. Absent = not
    yet (snapshot_list_failure_message says why, once a read failed), or backups are off:
    snapshot counts, Volume.last_backup_time, Project.snapshots and GetMachineResponse.deleted_projects
    are then not known, rather than none.
    """

    snapshot_list_failure_message: str = ""
    """Why the machine could not read that list, while backups are on and snapshot_list_time is
    absent: the backup repository's error, e.g. a wrong password or a host that does not answer.
    The machine keeps trying. Empty = no read has failed, or the list is known, or backups are
    off.
    """

    backup_retention_hours: int = 0
    """Snapshots are pruned once they are this many hours older than their project's newest.
    0 = kept forever: nothing deletes them.
    """

    acme_enabled: bool = False
    """True = a host that no certificate installed on the machine covers gets one from Let's Encrypt
    once it resolves to the machine. False, always written = such a host serves plain HTTP only.
    """

    apps_domain: str = ""
    """The person's domain on Pethost, e.g. "sam.pethost.app": theirs alone, so "my domain" or "my
    Pethost domain" means this one unless they name another. A route's host
    `<name>.<apps_domain>`, or apps_domain itself, works at once over HTTPS, with no DNS record
    to make, and a web port a project publishes gets such a host by itself (create_project). Only
    the person changes it, in the panel's settings. Empty = there is none: every host is a domain
    the person owns, and published ports all open on the machine.
    """

    daemon_version: str = ""

    docker_version: str = ""

    boot_time: datetime | None = None

    restart_required_time: datetime | None = None
    """When an update started to need a machine restart. Absent = none is needed."""

    scheduled_restart_time: datetime | None = None
    """When run_machine_action(restart_machine=) will restart it; later while what it waits for is still
    going on (RestartMachineAction.interrupt_operations). Absent = not scheduled.
    """

    sessions: Sequence[MachineSession] = ()
    """What people have open in the containers now, oldest first: at most 100, the most the machine
    holds at once.
    """

    alert_channels: Sequence[AlertDestination] = ()
    """Where Pethost tells the person of incidents: the account's channels that are on, email first,
    then the oldest. The person sets them in the panel's Settings → Alerts; no tool does. Empty =
    alerts reach nobody.
    """

    database_engines: Sequence[DatabaseEngineOffer] = ()
    """The databases the machine makes (create_database), one per engine, with the sizes they may
    take (run_project_action(set_database_size=)).
    """

    memory_limits_bytes: int = 0
    """The sum of every service's `mem_limit`. Limits, not a reservation: they may add up to more
    than memory_total_bytes. What the projects use is memory_used_bytes.
    """

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.machine_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Machine:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.machine_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class AlertDestination:
    """A channel Pethost tells the person of incidents on (Machine.alert_channels).

    Attributes:
        label: The chat's title, or "#ops · Acme". Empty for email.
    """

    kind: AlertChannelKind = AlertChannelKind.UNSPECIFIED

    label: str = ""
    """The chat's title, or "#ops · Acme". Empty for email."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.alert_destination_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> AlertDestination:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.alert_destination_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class MachineSession:
    """Something a person has open in a container: a web terminal (OpenTerminal), a database's client
    (OpenDatabaseClient), or, through SSH, a program, SFTP or one connection of a tunnel. It lasts
    until the program exits or the connection closes; run_machine_action(end_session_id=) ends it
    sooner.

    Attributes:
        session_id: For run_machine_action(end_session_id=).
        port: TUNNEL: the container's port.
        client_address: The person's IP address.
        ssh_key_label: Through SSH: the key they logged in with, as it was then. Empty for WEB_TERMINAL and
            DATABASE_CLIENT.
    """

    session_id: str = ""
    """For run_machine_action(end_session_id=)."""

    kind: MachineSessionKind = MachineSessionKind.UNSPECIFIED

    project_id: str = ""

    service: str = ""

    port: int = 0
    """TUNNEL: the container's port."""

    start_time: datetime | None = None

    client_address: str = ""
    """The person's IP address."""

    ssh_key_label: str = ""
    """Through SSH: the key they logged in with, as it was then. Empty for WEB_TERMINAL and
    DATABASE_CLIENT.
    """

    ssh_key_fingerprint: str = ""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.machine_session_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> MachineSession:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.machine_session_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class DiskUsage:
    """Where the disk goes; the rest of disk_used_bytes is the filesystem's own metadata and the
    machine's small files. Measured every few minutes.

    Attributes:
        build_cache_bytes: Absent = not known: Docker cannot size the build cache.
        container_layers_bytes: What containers wrote outside volumes.
        project_files_bytes: Project directories and operation logs.
        container_logs_bytes: Kept on the operating system's partition, outside disk_used_bytes; the machine bounds their
            age and size (QueryContainerLogsResponse.oldest_kept_time).
        http_traffic_bytes: The HTTP request log.
    """

    images_bytes: int = 0

    build_cache_bytes: int | None = None
    """Absent = not known: Docker cannot size the build cache."""

    volumes_bytes: int = 0

    container_layers_bytes: int = 0
    """What containers wrote outside volumes."""

    project_files_bytes: int = 0
    """Project directories and operation logs."""

    container_logs_bytes: int = 0
    """Kept on the operating system's partition, outside disk_used_bytes; the machine bounds their
    age and size (QueryContainerLogsResponse.oldest_kept_time).
    """

    http_traffic_bytes: int = 0
    """The HTTP request log."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.disk_usage_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> DiskUsage:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.disk_usage_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class SshKey:
    """
    Attributes:
        public_key: The public key, as in authorized_keys: "ssh-ed25519 AAAA..."; never a private key.
        label: Shown in the panel and session logs, e.g. "MacBook Pro".
        fingerprint: "SHA256:...". Ignored on input.
    """

    public_key: str = ""
    """The public key, as in authorized_keys: "ssh-ed25519 AAAA..."; never a private key."""

    label: str = ""
    """Shown in the panel and session logs, e.g. "MacBook Pro"."""

    fingerprint: str = ""
    """"SHA256:...". Ignored on input."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.ssh_key_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> SshKey:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.ssh_key_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class GithubConnection:
    """The panel's GitHub App, one for every account: projects are created from the repositories of
    the installations of it the account connected, on the person's own GitHub account or on an
    organization's; of an organization's, only those the person who connected it can read on
    GitHub now. Absent = GitHub is not set up on this panel.

    Attributes:
        app_name: As in https://github.com/apps/<app_name>.
        install_url: The panel's page that sends a signed-in person to GitHub to install the app on their
            repositories or their organization's, or to change which. On the way it connects every
            installation GitHub lists for them, such as one an owner of their organization made.
        repositories: The repositories of the account's installations, most recently pushed first, at most 200.
        repository_count: In all.
        webhooks_enabled: False = pushes reach the panel only by its check every 5 minutes, not at once.
    """

    app_name: str = ""
    """As in https://github.com/apps/<app_name>."""

    install_url: str = ""
    """The panel's page that sends a signed-in person to GitHub to install the app on their
    repositories or their organization's, or to change which. On the way it connects every
    installation GitHub lists for them, such as one an owner of their organization made.
    """

    repositories: Sequence[GithubRepository] = ()
    """The repositories of the account's installations, most recently pushed first, at most 200."""

    repository_count: int = 0
    """In all."""

    webhooks_enabled: bool = False
    """False = pushes reach the panel only by its check every 5 minutes, not at once."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.github_connection_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GithubConnection:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.github_connection_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class GithubRepository:
    """
    Attributes:
        repository: "owner/name".
    """

    repository: str = ""
    """"owner/name"."""

    default_branch: str = ""

    private: bool = False

    push_time: datetime | None = None

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.github_repository_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GithubRepository:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.github_repository_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class DeletedProject:
    """
    Attributes:
        newest_snapshot: Restore it to bring the project back as it was last backed up; get_project then pages the
            older ones (snapshots_before).
        snapshot_count: In all.
        moved_to: Set when the latest move of the project from or to this workspace took it to another one,
            and this workspace has had no other project of the id since, as a call for it here would
            answer ProjectMoved: call it there (`workspace`), which answers for it as it is now. A
            restore here makes another copy here, as it was last backed up here, and calls here then
            act on that copy.
    """

    project_id: str = ""

    newest_snapshot: Snapshot | None = None
    """Restore it to bring the project back as it was last backed up; get_project then pages the
    older ones (snapshots_before).
    """

    snapshot_count: int = 0
    """In all."""

    moved_to: MovedTo | None = None
    """Set when the latest move of the project from or to this workspace took it to another one,
    and this workspace has had no other project of the id since, as a call for it here would
    answer ProjectMoved: call it there (`workspace`), which answers for it as it is now. A
    restore here makes another copy here, as it was last backed up here, and calls here then
    act on that copy.
    """

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.deleted_project_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> DeletedProject:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.deleted_project_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class MovedTo:
    """Where a move took a project (move_project), and when."""

    workspace_id: str = ""

    workspace_name: str = ""

    move_time: datetime | None = None

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.moved_to_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> MovedTo:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.moved_to_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class RestartMachineAction:
    """
    Attributes:
        restart_time: Absent = now, or at_maintenance_window. InvalidArgumentError = in the past.
        at_maintenance_window: True = the next nightly window (Machine.scheduled_restart_time). Not with restart_time.
        interrupt_operations: False = wait for operations and nightly backups to end; true = cut them short.
    """

    restart_time: datetime | None = None
    """Absent = now, or at_maintenance_window. InvalidArgumentError = in the past."""

    at_maintenance_window: bool = False
    """True = the next nightly window (Machine.scheduled_restart_time). Not with restart_time."""

    interrupt_operations: bool = False
    """False = wait for operations and nightly backups to end; true = cut them short."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.restart_machine_action_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RestartMachineAction:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.restart_machine_action_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class RunMachineActionResponse:
    """
    Attributes:
        machine: As changed.
    """

    machine: Machine | None = None
    """As changed."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.run_machine_action_response_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RunMachineActionResponse:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.run_machine_action_response_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class ProjectMetadata:
    """
    Attributes:
        name: Empty = none: people see the id.
        description: One line.
        notes: Free text.
    """

    name: str | None = None
    """Empty = none: people see the id."""

    emoji: str | None = None

    description: str | None = None
    """One line."""

    notes: str | None = None
    """Free text."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.project_metadata_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ProjectMetadata:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.project_metadata_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class ProjectSummary:
    """
    Attributes:
        problems: Most urgent first. Empty = nothing wrong.
        services: By name.
        url: The first route's host as a URL, e.g. "https://recipes.example.com". Empty = no route.
        hosts: Every host its routes use, in the routes' order.
        http_traffic_last_day: The last day's requests, 5xx responses and latency, as in Project: query_http_traffic says
            which paths. Absent = no request.
        deploy_time: As in Project.
        running_operations: Operations in progress, newest first: a backup can run beside another one.
        pinned: A github project stays on its commit: GithubSource.pinned.
        disk_used_bytes: Its volumes, files, what its containers wrote outside volumes, and its images: one it shares
            with another project counts in both. Measured every few minutes.
        database: Set = a database project (create_database).
        uid: As Project.uid.
    """

    project_id: str = ""

    metadata: ProjectMetadata | None = None

    problems: Sequence[ProjectProblem] = ()
    """Most urgent first. Empty = nothing wrong."""

    services: Sequence[ServiceSummary] = ()
    """By name."""

    url: str = ""
    """The first route's host as a URL, e.g. "https://recipes.example.com". Empty = no route."""

    hosts: Sequence[str] = ()
    """Every host its routes use, in the routes' order."""

    http_traffic_last_day: HttpTrafficSummary | None = None
    """The last day's requests, 5xx responses and latency, as in Project: query_http_traffic says
    which paths. Absent = no request.
    """

    cpu_used_cores: float = 0.0

    memory_used_bytes: int = 0

    deploy_time: datetime | None = None
    """As in Project."""

    running_operations: Sequence[Operation] = ()
    """Operations in progress, newest first: a backup can run beside another one."""

    pinned: bool = False
    """A github project stays on its commit: GithubSource.pinned."""

    disk_used_bytes: int = 0
    """Its volumes, files, what its containers wrote outside volumes, and its images: one it shares
    with another project counts in both. Measured every few minutes.
    """

    database: DatabaseSummary | None = None
    """Set = a database project (create_database)."""

    uid: str = ""
    """As Project.uid."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.project_summary_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ProjectSummary:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.project_summary_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class ServiceSummary:
    service: str = ""

    state: ServiceState = ServiceState.UNSPECIFIED

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.service_summary_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ServiceSummary:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.service_summary_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class ProjectProblem:
    """Something that needs attention. A service has at most one, its cause first.

    Attributes:
        service: Empty = not about one service. DEPLOY_FAILED: the service that failed it, when one did.
        operation_id: DEPLOY_FAILED, DEPLOY_CANCELLED, BACKUP_FAILED, RESTORE_FAILED: the operation; get_operation
            gives its log.
        since_time: DEPLOY_FAILED, DEPLOY_CANCELLED, BACKUP_FAILED, RESTORE_FAILED: the operation's end.
            SERVICE_EXITED, RESTARTING and OUT_OF_MEMORY: when its last run ended, once it did; else its
            last start. AUTO_DEPLOY_REFUSED: when auto-deploy tried the commit. Absent = not known, as
            for UNHEALTHY.
        problem_message: One sentence for people, without a time of day (since_time has it), e.g. "bot fails its
            healthcheck: 11 failures in a row". A failed or cancelled deploy's also says whether it
            changed the project.
        incident_id: The open incident that records it (Project.incidents). Empty = none yet.
    """

    kind: ProjectProblemKind = ProjectProblemKind.UNSPECIFIED

    service: str = ""
    """Empty = not about one service. DEPLOY_FAILED: the service that failed it, when one did."""

    operation_id: str = ""
    """DEPLOY_FAILED, DEPLOY_CANCELLED, BACKUP_FAILED, RESTORE_FAILED: the operation; get_operation
    gives its log.
    """

    since_time: datetime | None = None
    """DEPLOY_FAILED, DEPLOY_CANCELLED, BACKUP_FAILED, RESTORE_FAILED: the operation's end.
    SERVICE_EXITED, RESTARTING and OUT_OF_MEMORY: when its last run ended, once it did; else its
    last start. AUTO_DEPLOY_REFUSED: when auto-deploy tried the commit. Absent = not known, as
    for UNHEALTHY.
    """

    problem_message: str = ""
    """One sentence for people, without a time of day (since_time has it), e.g. "bot fails its
    healthcheck: 11 failures in a row". A failed or cancelled deploy's also says whether it
    changed the project.
    """

    incident_id: str = ""
    """The open incident that records it (Project.incidents). Empty = none yet."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.project_problem_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ProjectProblem:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.project_problem_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class GetProjectResponse:
    project: Project | None = None

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.get_project_response_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetProjectResponse:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.get_project_response_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class Project:
    """
    Attributes:
        url: As in ProjectSummary.
        deploy_id: The operation_id of the deploy whose files the project has. For a deleted project brought
            back, the RESTORE that did it. Empty = no deploy yet.
        deploy_status: How that operation went, or is going. Unspecified = no deploy yet.
        deploy_time: When the current deploy made its files the project's. Absent = no deploy yet, or one that
            failed or was cancelled leaving no service with a container: nothing runs.
        x_pethost_applies_at_once: True = the current deploy succeeded and every service has a container, so a deploy whose
            files differ only inside `x-pethost` (or not at all) applies at once, with no build or pull,
            and no restart but the one deploy_project names. False = the next deploy runs in full.
        services: By name.
        volumes: Every one the machine holds for the project, by name.
        routes: x-pethost.routes as the machine holds them, in order: the list x_pethost.routes replaces, so
            send these back with your change to add, change or remove one.
        hosts: Every host of the routes, in the order of its first route.
        password_protected: True = every route asks visitors for the project's password (`x_pethost.password`). The
            password itself is never returned.
        operations: Newest first, every one the machine keeps: the newest 20, any still in progress, and however
            old, the current deploy's (deploy_id) and those whose files it keeps for a rollback
            (Operation.files_kept). Older ones are gone.
        snapshots: The newest 10, newest first, of those get_project's snapshots_before and
            snapshots_volume select. Empty while backups are off or the list is not read yet
            (snapshot_list_time).
        snapshot_count: The project's, in all; see snapshot_list_time.
        snapshot_list_time: When the machine read the list of snapshots that snapshot_count, Volume.snapshot_count and
            Volume.last_backup_time come from (Machine.snapshot_list_time, as sampled with them).
            Absent = the list is not known: backups are off, or it is not read yet
            (Machine.snapshot_list_failure_message says why); a count of 0 then does not mean none.
        http_traffic_last_day: Measured every few minutes.
        running_services_action: The start_services, stop_services or restart_services that runs now, whoever called it
            (run_project_action waits for its end). Until then the project takes no other action or
            deploy, and Service.state is still what it was before. Absent = none.
        alerts: What Pethost watches and how each part stands.
        incidents: The newest 5 that get_project(incidents_before=) selects, newest first: an open one in
            full but its evidence (GetIncident), a resolved one as its id, kind, service,
            operation_id, times, message, after_operation_id, quiet_reason and flapping.
        more_incidents: True = older ones remain: page with incidents_before and incidents_before_id.
        uptime_days: Oldest first, get_project(uptime_day_count=) of them, today's last.
        database: Set = a database project (create_database): its engine, its state and how apps sign in.
        linked_databases: The database projects this one reaches (link_database), each at the host of its project_id.
        workspace_id: The workspace it is in (Workspace.workspace_id): what a later call for it names as
            `workspace`.
        uid: Made when it was created, and kept by its backups, restores and moves: a project deleted
            and created again under the same project_id has another. Empty = not known yet.
        dependencies: The databases it is linked to (linked_databases), each with what move_project may do with it
            (switch_databases).
    """

    project_id: str = ""

    metadata: ProjectMetadata | None = None

    problems: Sequence[ProjectProblem] = ()

    url: str = ""
    """As in ProjectSummary."""

    cpu_used_cores: float = 0.0

    memory_used_bytes: int = 0

    deploy_id: str = ""
    """The operation_id of the deploy whose files the project has. For a deleted project brought
    back, the RESTORE that did it. Empty = no deploy yet.
    """

    deploy_status: OperationStatus = OperationStatus.UNSPECIFIED
    """How that operation went, or is going. Unspecified = no deploy yet."""

    deploy_time: datetime | None = None
    """When the current deploy made its files the project's. Absent = no deploy yet, or one that
    failed or was cancelled leaving no service with a container: nothing runs.
    """

    x_pethost_applies_at_once: bool = False
    """True = the current deploy succeeded and every service has a container, so a deploy whose
    files differ only inside `x-pethost` (or not at all) applies at once, with no build or pull,
    and no restart but the one deploy_project names. False = the next deploy runs in full.
    """

    services: Sequence[Service] = ()
    """By name."""

    volumes: Sequence[Volume] = ()
    """Every one the machine holds for the project, by name."""

    routes: Sequence[Route] = ()
    """x-pethost.routes as the machine holds them, in order: the list x_pethost.routes replaces, so
    send these back with your change to add, change or remove one.
    """

    hosts: Sequence[Host] = ()
    """Every host of the routes, in the order of its first route."""

    password_protected: bool = False
    """True = every route asks visitors for the project's password (`x_pethost.password`). The
    password itself is never returned.
    """

    operations: Sequence[Operation] = ()
    """Newest first, every one the machine keeps: the newest 20, any still in progress, and however
    old, the current deploy's (deploy_id) and those whose files it keeps for a rollback
    (Operation.files_kept). Older ones are gone.
    """

    snapshots: Sequence[Snapshot] = ()
    """The newest 10, newest first, of those get_project's snapshots_before and
    snapshots_volume select. Empty while backups are off or the list is not read yet
    (snapshot_list_time).
    """

    snapshot_count: int = 0
    """The project's, in all; see snapshot_list_time."""

    snapshot_list_time: datetime | None = None
    """When the machine read the list of snapshots that snapshot_count, Volume.snapshot_count and
    Volume.last_backup_time come from (Machine.snapshot_list_time, as sampled with them).
    Absent = the list is not known: backups are off, or it is not read yet
    (Machine.snapshot_list_failure_message says why); a count of 0 then does not mean none.
    """

    http_traffic_last_day: HttpTrafficSummary | None = None
    """Measured every few minutes."""

    source: ProjectSource | None = None

    running_services_action: RunningServicesAction | None = None
    """The start_services, stop_services or restart_services that runs now, whoever called it
    (run_project_action waits for its end). Until then the project takes no other action or
    deploy, and Service.state is still what it was before. Absent = none.
    """

    alerts: ProjectAlerts | None = None
    """What Pethost watches and how each part stands."""

    incidents: Sequence[Incident] = ()
    """The newest 5 that get_project(incidents_before=) selects, newest first: an open one in
    full but its evidence (GetIncident), a resolved one as its id, kind, service,
    operation_id, times, message, after_operation_id, quiet_reason and flapping.
    """

    more_incidents: bool = False
    """True = older ones remain: page with incidents_before and incidents_before_id."""

    uptime_days: Sequence[UptimeDay] = ()
    """Oldest first, get_project(uptime_day_count=) of them, today's last."""

    database: Database | None = None
    """Set = a database project (create_database): its engine, its state and how apps sign in."""

    linked_databases: Sequence[str] = ()
    """The database projects this one reaches (link_database), each at the host of its project_id."""

    workspace_id: str = ""
    """The workspace it is in (Workspace.workspace_id): what a later call for it names as
    `workspace`.
    """

    uid: str = ""
    """Made when it was created, and kept by its backups, restores and moves: a project deleted
    and created again under the same project_id has another. Empty = not known yet.
    """

    dependencies: Sequence[ProjectDependency] = ()
    """The databases it is linked to (linked_databases), each with what move_project may do with it
    (switch_databases).
    """

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.project_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Project:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.project_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class ProjectDependency:
    """A database a project is linked to, as move_project of the project sees it.

    Attributes:
        copy_database: The database inside it whose data a move copies, unless DatabaseSwitch.empty: the one the
            project signs in to, its own where it has a user of its own (Database.own_user_projects), else
            `app`. Empty = none can be: a Valkey, or a project whose id the engine keeps as a name of its
            own (`app`, `postgres`, `root`...), which uses a database there as the apps' user, so that a
            new one starts empty and one there is shared.
        env_prefix: The prefix of the lines the machine wrote into the project's /.env of how it signs in to it
            (e.g. DATABASE for DATABASE_URL, _HOST, _PORT, _USER, _PASSWORD and _NAME), which the
            destination writes anew. Empty = a person wrote them (link_database linked it): a move needs
            DatabaseSwitch.env_prefix.
    """

    database_project_id: str = ""

    copy_database: str = ""
    """The database inside it whose data a move copies, unless DatabaseSwitch.empty: the one the
    project signs in to, its own where it has a user of its own (Database.own_user_projects), else
    `app`. Empty = none can be: a Valkey, or a project whose id the engine keeps as a name of its
    own (`app`, `postgres`, `root`...), which uses a database there as the apps' user, so that a
    new one starts empty and one there is shared.
    """

    env_prefix: str = ""
    """The prefix of the lines the machine wrote into the project's /.env of how it signs in to it
    (e.g. DATABASE for DATABASE_URL, _HOST, _PORT, _USER, _PASSWORD and _NAME), which the
    destination writes anew. Empty = a person wrote them (link_database linked it): a move needs
    DatabaseSwitch.env_prefix.
    """

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.project_dependency_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ProjectDependency:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.project_dependency_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class RunningServicesAction:
    """A start, stop or restart of services that has not ended yet.

    Attributes:
        services: Those it acts on.
    """

    kind: ServicesActionKind = ServicesActionKind.UNSPECIFIED

    services: Sequence[str] = ()
    """Those it acts on."""

    start_time: datetime | None = None

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.running_services_action_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RunningServicesAction:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.running_services_action_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True, init=False)
class ProjectSource:
    """Where the files come from (THE PROJECT IS ITS DIRECTORY).

    At most one of `files`, `github`. The others are None.

    Attributes:
        files: True = the files live on the machine.
    """

    files: bool | None = None
    """True = the files live on the machine."""

    github: GithubSource | None = None

    @overload
    def __init__(
        self,
        *,
        files: None = None,
        github: None = None,
    ) -> None: ...

    @overload
    def __init__(
        self,
        *,
        files: bool,
        github: None = None,
    ) -> None: ...

    @overload
    def __init__(
        self,
        *,
        files: None = None,
        github: GithubSource,
    ) -> None: ...

    def __init__(
        self,
        *,
        files: bool | None = None,
        github: GithubSource | None = None,
    ) -> None:
        _one_of("ProjectSource", files=files, github=github)
        object.__setattr__(self, "files", files)
        object.__setattr__(self, "github", github)

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.project_source_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ProjectSource:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.project_source_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class GithubSource:
    """Input: an absent field keeps its value (set_source) or takes its default (new source).

    Attributes:
        repository: "owner/name", one of GetMachineResponse.github.repositories.
        branch: Empty = the default branch, also when absent on a new source.
        directory: The project's directory in it, e.g. "apps/web"; empty = the root.
        auto_deploy: True = deploy each new newest_commit, each tried once. Deploying another commit turns it off;
            only set_source turns it on. Default true; always written on output.
        newest_commit: Output: the branch's newest commit touching the directory, as of the last push or 5-minute
            check.
        deployed_commit: Output: the commit the files are at. Absent = no deploy, or the files came from another source.
        pinned: Output: deployed_commit set and auto_deploy off, e.g. after a rollback.
        auto_deploy_pending: Output: true = auto-deploy will deploy newest_commit (not yet tried) once the project is free.
            A tried commit that failed or was refused waits for a person: deploy_project or a new push.
    """

    repository: str | None = None
    """"owner/name", one of GetMachineResponse.github.repositories."""

    branch: str | None = None
    """Empty = the default branch, also when absent on a new source."""

    directory: str | None = None
    """The project's directory in it, e.g. "apps/web"; empty = the root."""

    auto_deploy: bool | None = None
    """True = deploy each new newest_commit, each tried once. Deploying another commit turns it off;
    only set_source turns it on. Default true; always written on output.
    """

    newest_commit: GithubCommit | None = None
    """Output: the branch's newest commit touching the directory, as of the last push or 5-minute
    check.
    """

    deployed_commit: GithubCommit | None = None
    """Output: the commit the files are at. Absent = no deploy, or the files came from another source."""

    pinned: bool = False
    """Output: deployed_commit set and auto_deploy off, e.g. after a rollback."""

    auto_deploy_pending: bool = False
    """Output: true = auto-deploy will deploy newest_commit (not yet tried) once the project is free.
    A tried commit that failed or was refused waits for a person: deploy_project or a new push.
    """

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.github_source_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GithubSource:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.github_source_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class GithubCommit:
    """
    Attributes:
        sha: Full.
        title: First line of its message. Untrusted.
        url: On github.com.
    """

    sha: str = ""
    """Full."""

    title: str = ""
    """First line of its message. Untrusted."""

    url: str = ""
    """On github.com."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.github_commit_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GithubCommit:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.github_commit_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class Service:
    """
    Attributes:
        container_running: True = its container runs, as run_service_command, OpenTerminal and read_path of its own files
            (outside volumes) need: in RUNNING, HEALTHY and UNHEALTHY, and in STARTING once its process
            started.
        image: The image as compose.yaml names it; for `build:` without `image:`, the name Compose gives.
        builds_image: Built on the machine from a `build:` section.
        image_digest: The registry digest it was pulled as, "sha256:...". Empty for a built image.
        image_size_bytes: Absent until the machine next measures sizes, every few minutes, as after a build or pull.
        command: What the main process runs, as compose.yaml writes it (entrypoint, then command), `${...}`
            not interpolated, so that no value of an env file shows; the image's own argv when
            compose.yaml writes neither. Empty = not known without those values: compose.yaml loads only
            interpolated, e.g. with an `include` path from .env.
        start_time: Of the current or last run.
        finish_time: Set once it exited, and while Docker waits to restart it: when, with what code (0 = a clean
            exit: a job that finished, or a server stopped; 137 = killed), and whether a process of it was
            killed for exceeding its memory.
        restart_count: Restarts by Docker since the container was created.
        memory_limit_bytes: 0 = no limit: it shares the machine.
        cpu_limit_cores: 0 = no limit.
        writable_layer_bytes: Written outside volumes: lost on a recreate.
        ports: The ports it is reached at, as far as the machine knows: those compose.yaml or its image
            declares and those its routes send to. The project's other services reach it at
            `<service>:<port>`.
        listening_ports: The TCP ports its processes listen on now, at an address the proxy and the other services
            reach: a route's port must be one of them. Empty = it does not run, or listens on none.
        published_ports: The ports `ports:` opens on the machine now: not one a route serves, nor one bound to
            127.0.0.1.
        health_check: Absent = no healthcheck.
        environment: What the container is configured with, not what its image sets.
        env_files: The files its `env_file:` names, as compose.yaml writes them, e.g. "./.env": relative to the
            project directory. Change them with deploy_project(files=).
        ssh_command: What the person runs in their own terminal for a shell in its container, e.g.
            "ssh web.notes@m1.pethost.dev". It works once one of their public keys is among
            Machine.ssh_keys.
        ssh_login: The address ssh_command logs in at, e.g. "web.notes@m1.pethost.dev": scp, sftp, rsync and
            `ssh -L` tunnels take it too. Empty when ssh_command is.
    """

    service: str = ""

    state: ServiceState = ServiceState.UNSPECIFIED

    container_running: bool = False
    """True = its container runs, as run_service_command, OpenTerminal and read_path of its own files
    (outside volumes) need: in RUNNING, HEALTHY and UNHEALTHY, and in STARTING once its process
    started.
    """

    image: str = ""
    """The image as compose.yaml names it; for `build:` without `image:`, the name Compose gives."""

    builds_image: bool = False
    """Built on the machine from a `build:` section."""

    image_digest: str = ""
    """The registry digest it was pulled as, "sha256:...". Empty for a built image."""

    image_size_bytes: int = 0
    """Absent until the machine next measures sizes, every few minutes, as after a build or pull."""

    command: Sequence[str] = ()
    """What the main process runs, as compose.yaml writes it (entrypoint, then command), `${...}`
    not interpolated, so that no value of an env file shows; the image's own argv when
    compose.yaml writes neither. Empty = not known without those values: compose.yaml loads only
    interpolated, e.g. with an `include` path from .env.
    """

    run_as_user: str = ""

    start_time: datetime | None = None
    """Of the current or last run."""

    finish_time: datetime | None = None
    """Set once it exited, and while Docker waits to restart it: when, with what code (0 = a clean
    exit: a job that finished, or a server stopped; 137 = killed), and whether a process of it was
    killed for exceeding its memory.
    """

    exit_code: int | None = None

    out_of_memory: bool = False

    restart_count: int = 0
    """Restarts by Docker since the container was created."""

    cpu_used_cores: float = 0.0

    memory_used_bytes: int = 0

    memory_limit_bytes: int = 0
    """0 = no limit: it shares the machine."""

    cpu_limit_cores: float = 0.0
    """0 = no limit."""

    writable_layer_bytes: int = 0
    """Written outside volumes: lost on a recreate."""

    ports: Sequence[int] = ()
    """The ports it is reached at, as far as the machine knows: those compose.yaml or its image
    declares and those its routes send to. The project's other services reach it at
    `<service>:<port>`.
    """

    listening_ports: Sequence[int] = ()
    """The TCP ports its processes listen on now, at an address the proxy and the other services
    reach: a route's port must be one of them. Empty = it does not run, or listens on none.
    """

    published_ports: Sequence[PublishedPort] = ()
    """The ports `ports:` opens on the machine now: not one a route serves, nor one bound to
    127.0.0.1.
    """

    volume_mounts: Sequence[VolumeMount] = ()

    restart_policy: RestartPolicy = RestartPolicy.UNSPECIFIED

    health_check: HealthCheck | None = None
    """Absent = no healthcheck."""

    environment: Sequence[EnvironmentVariable] = ()
    """What the container is configured with, not what its image sets."""

    env_files: Sequence[str] = ()
    """The files its `env_file:` names, as compose.yaml writes them, e.g. "./.env": relative to the
    project directory. Change them with deploy_project(files=).
    """

    ssh_command: str = ""
    """What the person runs in their own terminal for a shell in its container, e.g.
    "ssh web.notes@m1.pethost.dev". It works once one of their public keys is among
    Machine.ssh_keys.
    """

    ssh_login: str = ""
    """The address ssh_command logs in at, e.g. "web.notes@m1.pethost.dev": scp, sftp, rsync and
    `ssh -L` tunnels take it too. Empty when ssh_command is.
    """

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.service_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Service:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.service_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class PublishedPort:
    """A port that `ports:` opens on the machine directly, to anyone, bypassing the proxy.

    Attributes:
        machine_port: 0 = Docker picks one when the container starts.
        protocol: "tcp", "udp" or "sctp".
    """

    machine_port: int = 0
    """0 = Docker picks one when the container starts."""

    container_port: int = 0

    protocol: str = ""
    """"tcp", "udp" or "sctp"."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.published_port_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> PublishedPort:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.published_port_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class VolumeMount:
    """
    Attributes:
        container_path: E.g. "/var/lib/postgresql/data".
    """

    volume: str = ""

    container_path: str = ""
    """E.g. "/var/lib/postgresql/data"."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.volume_mount_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> VolumeMount:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.volume_mount_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class HealthCheck:
    """The healthcheck Docker runs: compose.yaml's, else the image's HEALTHCHECK.

    Attributes:
        command: The program and its arguments, e.g. ["curl", "-f", "http://localhost:8000/health"]; a test
            written as a shell line is ["/bin/sh", "-c", <line>]. Written and known as Service.command
            is: compose.yaml's `healthcheck.test`, else the image's.
        interval_seconds: How often Docker runs it.
        status: Absent while the service is not running.
        recent_results_passed: Up to the last 5 checks, oldest first.
        last_failure_output: Of the latest failed check, at most 4 KiB. Untrusted.
    """

    command: Sequence[str] = ()
    """The program and its arguments, e.g. ["curl", "-f", "http://localhost:8000/health"]; a test
    written as a shell line is ["/bin/sh", "-c", <line>]. Written and known as Service.command
    is: compose.yaml's `healthcheck.test`, else the image's.
    """

    interval_seconds: int = 0
    """How often Docker runs it."""

    status: HealthStatus = HealthStatus.UNSPECIFIED
    """Absent while the service is not running."""

    consecutive_failure_count: int = 0

    recent_results_passed: Sequence[bool] = ()
    """Up to the last 5 checks, oldest first."""

    last_failure_output: str = ""
    """Of the latest failed check, at most 4 KiB. Untrusted."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.health_check_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> HealthCheck:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.health_check_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class EnvironmentVariable:
    """
    Attributes:
        value: Absent when empty, when `secret` and get_project had no include_secret_values, or when
            value_left_out.
        secret: True = its value is not empty and comes from an env file, directly or through `${...}` in
            compose.yaml: env files hold the secrets. Empty values, and values written in compose.yaml
            itself, are not secret. The machine hides these values in operation logs too.
        source_file: The file to edit to change it, absolute in the project's directory: "/compose.yaml" (the
            service's `environment:`, which wins) or the env file it comes from, e.g. "/.env",
            "/web.env". Empty = the machine cannot tell, as when compose.yaml takes that file's path
            from .env.
        from_env_file_variables: When compose.yaml builds it from `${...}`: the .env variables to edit to change it.
        value_left_out: True = the value is left out: the project's values together hold more than about 64 KiB.
            Read source_file with read_path.
    """

    name: str = ""

    value: str = ""
    """Absent when empty, when `secret` and get_project had no include_secret_values, or when
    value_left_out.
    """

    secret: bool = False
    """True = its value is not empty and comes from an env file, directly or through `${...}` in
    compose.yaml: env files hold the secrets. Empty values, and values written in compose.yaml
    itself, are not secret. The machine hides these values in operation logs too.
    """

    source_file: str = ""
    """The file to edit to change it, absolute in the project's directory: "/compose.yaml" (the
    service's `environment:`, which wins) or the env file it comes from, e.g. "/.env",
    "/web.env". Empty = the machine cannot tell, as when compose.yaml takes that file's path
    from .env.
    """

    from_env_file_variables: Sequence[str] = ()
    """When compose.yaml builds it from `${...}`: the .env variables to edit to change it."""

    value_left_out: bool = False
    """True = the value is left out: the project's values together hold more than about 64 KiB.
    Read source_file with read_path.
    """

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.environment_variable_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> EnvironmentVariable:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.environment_variable_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class Volume:
    """
    Attributes:
        size_bytes: Measured every few minutes.
        last_backup_time: Of the newest snapshot that holds this volume. Absent = no snapshot holds it, or the list is
            not known (Project.snapshot_list_time).
        snapshot_count: The snapshots that hold it, in all; get_project(snapshots_volume=) lists them. See
            Project.snapshot_list_time.
        declared: False, always written = compose.yaml no longer declares it, so no service mounts it: it
            keeps its data and is in every backup until run_project_action(delete_volume=) or the project is
            deleted. read_path
            reads it with the volume root, restore_snapshot restores it, and declaring it again mounts it
            as it is.
    """

    volume: str = ""

    size_bytes: int = 0
    """Measured every few minutes."""

    mounted_by: Sequence[VolumeMountedBy] = ()

    last_backup_time: datetime | None = None
    """Of the newest snapshot that holds this volume. Absent = no snapshot holds it, or the list is
    not known (Project.snapshot_list_time).
    """

    snapshot_count: int = 0
    """The snapshots that hold it, in all; get_project(snapshots_volume=) lists them. See
    Project.snapshot_list_time.
    """

    declared: bool = False
    """False, always written = compose.yaml no longer declares it, so no service mounts it: it
    keeps its data and is in every backup until run_project_action(delete_volume=) or the project is
    deleted. read_path
    reads it with the volume root, restore_snapshot restores it, and declaring it again mounts it
    as it is.
    """

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.volume_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Volume:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.volume_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class VolumeMountedBy:
    service: str = ""

    container_path: str = ""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.volume_mounted_by_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> VolumeMountedBy:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.volume_mounted_by_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class Host:
    """A host of Project.routes, with its certificate.

    Attributes:
        host: As x-pethost.routes[].host.
        url: "https://<host>" once its certificate is served, and plain HTTP is redirected there; until
            then "http://<host>", which reaches the services. For AUTOMATIC, the host must resolve to
            the machine first. A protected project (Project.password_protected) is never served over
            plain HTTP: it is always redirected, so the host answers only once its certificate is served.
        certificate_expire_time: When the certificate served expires. Absent = none is served yet.
        unavailable_message: Why the host answers nobody: a name under the panel's domain that is not one label under
            Machine.apps_domain (another account's, or two labels deep): change its host. One under a
            former apps_domain of this account moves by itself to the same name under the new one, within
            a minute of the change, unless the project's last deploy failed or another project has that
            name. Empty = it answers, or it is the person's own domain.
        own_domain: A domain the person owns, outside the panel's domain and the machines' names: it answers
            once its DNS points at Machine.hostname (a CNAME, an ALIAS at the apex). False = a name of
            Pethost's: under Machine.apps_domain, or unavailable_message says why it answers nobody.
    """

    host: str = ""
    """As x-pethost.routes[].host."""

    url: str = ""
    """"https://<host>" once its certificate is served, and plain HTTP is redirected there; until
    then "http://<host>", which reaches the services. For AUTOMATIC, the host must resolve to
    the machine first. A protected project (Project.password_protected) is never served over
    plain HTTP: it is always redirected, so the host answers only once its certificate is served.
    """

    certificate_source: CertificateSource = CertificateSource.UNSPECIFIED

    certificate_expire_time: datetime | None = None
    """When the certificate served expires. Absent = none is served yet."""

    unavailable_message: str = ""
    """Why the host answers nobody: a name under the panel's domain that is not one label under
    Machine.apps_domain (another account's, or two labels deep): change its host. One under a
    former apps_domain of this account moves by itself to the same name under the new one, within
    a minute of the change, unless the project's last deploy failed or another project has that
    name. Empty = it answers, or it is the person's own domain.
    """

    own_domain: bool = False
    """A domain the person owns, outside the panel's domain and the machines' names: it answers
    once its DNS points at Machine.hostname (a CNAME, an ALIAS at the apex). False = a name of
    Pethost's: under Machine.apps_domain, or unavailable_message says why it answers nobody.
    """

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.host_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Host:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.host_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class Route:
    """An x-pethost route: requests for `host` under `path` go to `port` of `service`. The field
    names are the YAML keys.

    Attributes:
        host: `<name>.<Machine.apps_domain>`, the person's domain on Pethost: HTTPS at once, nothing to set
            up. Or a domain they own: a CNAME to Machine.hostname (an ALIAS at the apex, never an IP
            address), certified once it resolves.
        path: Whole segments, the longest wins. Empty = "/": every path.
        port: The port the service listens on in its container, at 0.0.0.0.
        strip_path: True = the path's prefix is removed from the request.
    """

    host: str = ""
    """`<name>.<Machine.apps_domain>`, the person's domain on Pethost: HTTPS at once, nothing to set
    up. Or a domain they own: a CNAME to Machine.hostname (an ALIAS at the apex, never an IP
    address), certified once it resolves.
    """

    path: str = ""
    """Whole segments, the longest wins. Empty = "/": every path."""

    service: str = ""

    port: int = 0
    """The port the service listens on in its container, at 0.0.0.0."""

    strip_path: bool = False
    """True = the path's prefix is removed from the request."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.route_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Route:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.route_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class Operation:
    """
    Attributes:
        finish_time: Absent while in progress.
        failure_message: When FAILED: why, for people. The log says more.
        deploy_failure_reason: DEPLOY or RECREATE_SERVICE that FAILED: why, to branch on.
        made_current: DEPLOY, or a RESTORE that brought a deleted project back: true = it made its files the
            project's. It stays true once a later deploy replaces them: Project.deploy_id names the one
            whose files the project has now. A deploy switches the files partway, when it starts the
            containers, so one that FAILED or was CANCELLED without it left the files as they were: to
            retry, send all its changes again. A project's first deploy has it from its start: its files
            stay however it ends, to fix and deploy again.
        service: RECREATE_SERVICE: the service. A failed DEPLOY or RECREATE_SERVICE: the service that failed.
        failed_exit_code: DEPLOY or RECREATE_SERVICE that failed CONTAINER_EXITED.
        snapshot_id: BACKUP, or DELETE's final backup, that succeeded: the snapshot taken. RESTORE: the snapshot
            restored.
        restored_volumes: RESTORE: the volumes it replaced.
        undo_snapshot_id: RESTORE: the backup taken first; restore it to undo. Empty = none was taken.
        github_commit: DEPLOY of a github project: the commit its files are, also when it changed only /.env or
            x-pethost.
        archive_name: DEPLOY of an uploaded archive: its file name.
        adjustments: DEPLOY: what making that version changed that its request did not write, for people: the
            earlier deploy whose files it took, the compose file it took or wrote for a Dockerfile, the
            compose files it left out, the project's /.env and x-pethost kept in place of the version's
            own. Nothing else in the compose file is changed: it runs as written.
        changed_paths: DEPLOY: the paths its request changed, for people, the first 10: deploy_project(files=), or
            create_project's files; a move lists both paths. A commit's or an
            archive's own files are not listed: github_commit or archive_name says what they brought.
        changed_path_count: DEPLOY: the paths its request changed, in all.
        files_kept: DEPLOY: true = the project can go back to the files it deployed, which are no longer its own:
            deploy_project(rollback_deploy_id=) puts them back (a github project: deploy its github_commit,
            another commit of the same source, as deploy_project(commit=)). The machine keeps the 3 newest
            versions of the files before the current one; of deploys that changed only /.env or x-pethost,
            whose files are the same, the newest has it.
        files_operation_id: DEPLOY: the deploy that first deployed its files: itself when its request brought or changed
            files (a commit, an archive, a file other than /.env); else an earlier one, as after a deploy
            that changed only /.env or x-pethost.
        database_memory_limit_bytes: DEPLOY of a size change (run_project_action(set_database_size=)): the size it gave the database.
    """

    operation_id: str = ""

    kind: OperationKind = OperationKind.UNSPECIFIED

    status: OperationStatus = OperationStatus.UNSPECIFIED

    start_time: datetime | None = None

    finish_time: datetime | None = None
    """Absent while in progress."""

    failure_message: str = ""
    """When FAILED: why, for people. The log says more."""

    deploy_failure_reason: DeployFailureReason = DeployFailureReason.UNSPECIFIED
    """DEPLOY or RECREATE_SERVICE that FAILED: why, to branch on."""

    made_current: bool = False
    """DEPLOY, or a RESTORE that brought a deleted project back: true = it made its files the
    project's. It stays true once a later deploy replaces them: Project.deploy_id names the one
    whose files the project has now. A deploy switches the files partway, when it starts the
    containers, so one that FAILED or was CANCELLED without it left the files as they were: to
    retry, send all its changes again. A project's first deploy has it from its start: its files
    stay however it ends, to fix and deploy again.
    """

    service: str = ""
    """RECREATE_SERVICE: the service. A failed DEPLOY or RECREATE_SERVICE: the service that failed."""

    failed_exit_code: int = 0
    """DEPLOY or RECREATE_SERVICE that failed CONTAINER_EXITED."""

    snapshot_id: str = ""
    """BACKUP, or DELETE's final backup, that succeeded: the snapshot taken. RESTORE: the snapshot
    restored.
    """

    restored_volumes: Sequence[str] = ()
    """RESTORE: the volumes it replaced."""

    undo_snapshot_id: str = ""
    """RESTORE: the backup taken first; restore it to undo. Empty = none was taken."""

    github_commit: GithubCommit | None = None
    """DEPLOY of a github project: the commit its files are, also when it changed only /.env or
    x-pethost.
    """

    archive_name: str = ""
    """DEPLOY of an uploaded archive: its file name."""

    adjustments: Sequence[str] = ()
    """DEPLOY: what making that version changed that its request did not write, for people: the
    earlier deploy whose files it took, the compose file it took or wrote for a Dockerfile, the
    compose files it left out, the project's /.env and x-pethost kept in place of the version's
    own. Nothing else in the compose file is changed: it runs as written.
    """

    changed_paths: Sequence[str] = ()
    """DEPLOY: the paths its request changed, for people, the first 10: deploy_project(files=), or
    create_project's files; a move lists both paths. A commit's or an
    archive's own files are not listed: github_commit or archive_name says what they brought.
    """

    changed_path_count: int = 0
    """DEPLOY: the paths its request changed, in all."""

    files_kept: bool = False
    """DEPLOY: true = the project can go back to the files it deployed, which are no longer its own:
    deploy_project(rollback_deploy_id=) puts them back (a github project: deploy its github_commit,
    another commit of the same source, as deploy_project(commit=)). The machine keeps the 3 newest
    versions of the files before the current one; of deploys that changed only /.env or x-pethost,
    whose files are the same, the newest has it.
    """

    files_operation_id: str = ""
    """DEPLOY: the deploy that first deployed its files: itself when its request brought or changed
    files (a commit, an archive, a file other than /.env); else an earlier one, as after a deploy
    that changed only /.env or x-pethost.
    """

    database_memory_limit_bytes: int = 0
    """DEPLOY of a size change (run_project_action(set_database_size=)): the size it gave the database."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.operation_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Operation:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.operation_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class Snapshot:
    """
    Attributes:
        size_bytes: Of its files, the directory and every volume. 0 = not known.
        volumes: The volumes it holds, besides the project's directory.
    """

    snapshot_id: str = ""

    create_time: datetime | None = None

    size_bytes: int = 0
    """Of its files, the directory and every volume. 0 = not known."""

    volumes: Sequence[str] = ()
    """The volumes it holds, besides the project's directory."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.snapshot_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Snapshot:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.snapshot_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class HttpTrafficSummary:
    """
    Attributes:
        server_error_count: 5xx responses.
        latency_p50_ms: Of responses: WebSockets, logged when they close, count as requests but not here.
    """

    request_count: int = 0

    server_error_count: int = 0
    """5xx responses."""

    latency_p50_ms: int = 0
    """Of responses: WebSockets, logged when they close, count as requests but not here."""

    latency_p95_ms: int = 0

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.http_traffic_summary_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> HttpTrafficSummary:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.http_traffic_summary_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class DatabaseLinkRequest:
    database_project_id: str = ""

    own_user: bool = False

    env_prefix: str = ""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.database_link_request_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> DatabaseLinkRequest:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.database_link_request_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class CreateProjectResponse:
    """
    Attributes:
        operation: The first deploy: finished, or IN_PROGRESS when wait_seconds ran out (then get_operation).
            Absent when violations stopped it: nothing was created.
        adjustments: With violations: what the machine had changed, as in Operation.adjustments. A deploy that
            started lists them in operation.adjustments only.
        project: Once the operation ended, however it did: the project as get_project returns it.
        log: The log's last lines, unless it SUCCEEDED: why it FAILED, or what it is doing.
    """

    operation: Operation | None = None
    """The first deploy: finished, or IN_PROGRESS when wait_seconds ran out (then get_operation).
    Absent when violations stopped it: nothing was created.
    """

    violations: Sequence[SpecViolation] = ()

    adjustments: Sequence[str] = ()
    """With violations: what the machine had changed, as in Operation.adjustments. A deploy that
    started lists them in operation.adjustments only.
    """

    project: Project | None = None
    """Once the operation ended, however it did: the project as get_project returns it."""

    log: Sequence[OperationLogLine] = ()
    """The log's last lines, unless it SUCCEEDED: why it FAILED, or what it is doing."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.create_project_response_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CreateProjectResponse:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.create_project_response_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class MountVolume:
    """Adds `<volume>:<container_path>` to the service, declaring the volume if needed.

    Attributes:
        service: A service of compose.yaml.
        volume: New, or one of Project.volumes.
        container_path: Absolute, e.g. "/data".
    """

    service: str = ""
    """A service of compose.yaml."""

    volume: str = ""
    """New, or one of Project.volumes."""

    container_path: str = ""
    """Absolute, e.g. "/data"."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.mount_volume_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> MountVolume:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.mount_volume_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class ProjectExtension:
    """x-pethost as data. Absent parts stay.

    Attributes:
        metadata: Sets the fields given; an empty one is removed.
        routes: The project's routes from now on: these replace all it has, so send Project.routes with your
            change to add, change or remove one. Empty = they stay.
        remove_routes: True = the project has no route from now on. Not with routes.
        password: Visitors of every route must enter it. Empty = it stays.
        remove_password: True = no password. Not with password.
    """

    metadata: ProjectMetadata | None = None
    """Sets the fields given; an empty one is removed."""

    routes: Sequence[Route] = ()
    """The project's routes from now on: these replace all it has, so send Project.routes with your
    change to add, change or remove one. Empty = they stay.
    """

    remove_routes: bool = False
    """True = the project has no route from now on. Not with routes."""

    password: str = ""
    """Visitors of every route must enter it. Empty = it stays."""

    remove_password: bool = False
    """True = no password. Not with password."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.project_extension_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ProjectExtension:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.project_extension_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True, init=False)
class FileChange:
    """`path` and exactly one change.

    At most one of `text`, `data`, `make_directory`, `delete`, `delete_tree`, `rename_to`. The others are None.

    Attributes:
        path: Absolute in the project's directory.
        text: Writes the file as UTF-8 text, creating parents.
        data: Writes the file as bytes, likewise.
        make_directory: True = creates it and its parents.
        delete: True = deletes the file, symlink or empty directory.
        delete_tree: True = deletes a directory recursively, if present.
        rename_to: Moves it to this path.
        executable: With text or data: mode 0755, not 0644.
    """

    path: str = ""
    """Absolute in the project's directory."""

    text: str | None = None
    """Writes the file as UTF-8 text, creating parents."""

    data: bytes | None = None
    """Writes the file as bytes, likewise."""

    make_directory: bool | None = None
    """True = creates it and its parents."""

    delete: bool | None = None
    """True = deletes the file, symlink or empty directory."""

    delete_tree: bool | None = None
    """True = deletes a directory recursively, if present."""

    rename_to: str | None = None
    """Moves it to this path."""

    executable: bool = False
    """With text or data: mode 0755, not 0644."""

    @overload
    def __init__(
        self,
        *,
        path: str = "",
        text: None = None,
        data: None = None,
        make_directory: None = None,
        delete: None = None,
        delete_tree: None = None,
        rename_to: None = None,
        executable: bool = False,
    ) -> None: ...

    @overload
    def __init__(
        self,
        *,
        path: str = "",
        text: str,
        data: None = None,
        make_directory: None = None,
        delete: None = None,
        delete_tree: None = None,
        rename_to: None = None,
        executable: bool = False,
    ) -> None: ...

    @overload
    def __init__(
        self,
        *,
        path: str = "",
        text: None = None,
        data: bytes,
        make_directory: None = None,
        delete: None = None,
        delete_tree: None = None,
        rename_to: None = None,
        executable: bool = False,
    ) -> None: ...

    @overload
    def __init__(
        self,
        *,
        path: str = "",
        text: None = None,
        data: None = None,
        make_directory: bool,
        delete: None = None,
        delete_tree: None = None,
        rename_to: None = None,
        executable: bool = False,
    ) -> None: ...

    @overload
    def __init__(
        self,
        *,
        path: str = "",
        text: None = None,
        data: None = None,
        make_directory: None = None,
        delete: bool,
        delete_tree: None = None,
        rename_to: None = None,
        executable: bool = False,
    ) -> None: ...

    @overload
    def __init__(
        self,
        *,
        path: str = "",
        text: None = None,
        data: None = None,
        make_directory: None = None,
        delete: None = None,
        delete_tree: bool,
        rename_to: None = None,
        executable: bool = False,
    ) -> None: ...

    @overload
    def __init__(
        self,
        *,
        path: str = "",
        text: None = None,
        data: None = None,
        make_directory: None = None,
        delete: None = None,
        delete_tree: None = None,
        rename_to: str,
        executable: bool = False,
    ) -> None: ...

    def __init__(
        self,
        *,
        path: str = "",
        text: str | None = None,
        data: bytes | None = None,
        make_directory: bool | None = None,
        delete: bool | None = None,
        delete_tree: bool | None = None,
        rename_to: str | None = None,
        executable: bool = False,
    ) -> None:
        _one_of("FileChange", text=text, data=data, make_directory=make_directory, delete=delete, delete_tree=delete_tree, rename_to=rename_to)
        object.__setattr__(self, "path", path)
        object.__setattr__(self, "text", text)
        object.__setattr__(self, "data", data)
        object.__setattr__(self, "make_directory", make_directory)
        object.__setattr__(self, "delete", delete)
        object.__setattr__(self, "delete_tree", delete_tree)
        object.__setattr__(self, "rename_to", rename_to)
        object.__setattr__(self, "executable", executable)

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.file_change_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> FileChange:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.file_change_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class DeployProjectResponse:
    """
    Attributes:
        operation: The deploy: finished, or IN_PROGRESS when wait_seconds ran out (then get_operation). Absent
            when violations stopped it.
        violations: Why the files cannot be deployed: nothing changed and no operation started.
        adjustments: As in CreateProjectResponse: with violations only.
        project: Once the operation ended, however it did: the project as get_project returns it.
        log: The log's last lines, unless it SUCCEEDED: why it FAILED, or what it is doing.
    """

    operation: Operation | None = None
    """The deploy: finished, or IN_PROGRESS when wait_seconds ran out (then get_operation). Absent
    when violations stopped it.
    """

    violations: Sequence[SpecViolation] = ()
    """Why the files cannot be deployed: nothing changed and no operation started."""

    adjustments: Sequence[str] = ()
    """As in CreateProjectResponse: with violations only."""

    project: Project | None = None
    """Once the operation ended, however it did: the project as get_project returns it."""

    log: Sequence[OperationLogLine] = ()
    """The log's last lines, unless it SUCCEEDED: why it FAILED, or what it is doing."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.deploy_project_response_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> DeployProjectResponse:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.deploy_project_response_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class SpecViolation:
    """
    Attributes:
        service: Empty = not about one service.
        location: In compose.yaml, down to the key it is about, e.g. "services.db.volumes[0]",
            "x-pethost.routes[2].host"; or a file's absolute path, e.g. "/.env".
        violation_message: What is wrong and what to write instead.
    """

    service: str = ""
    """Empty = not about one service."""

    location: str = ""
    """In compose.yaml, down to the key it is about, e.g. "services.db.volumes[0]",
    "x-pethost.routes[2].host"; or a file's absolute path, e.g. "/.env".
    """

    violation_message: str = ""
    """What is wrong and what to write instead."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.spec_violation_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> SpecViolation:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.spec_violation_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class DatabaseSwitch:
    """A database the moved project is linked to, which stays here with its other apps, if any, and
    what the project uses instead in the destination: a database of the same engine, the lines of
    how it signs in to it in its /.env written anew. On Postgres and MariaDB it signs in there as a
    user of its own, to a database of its own, which gets the data of ProjectDependency
    .copy_database unless empty; a Valkey's it shares as its one user, and so does a project whose
    id the engine keeps as a name of its own (copy_database empty) on Postgres and MariaDB. Once the
    move succeeded, the user and database the project had of its own here, if it had them, are
    dropped with it, as any delete does: so empty, where it had them, deletes that data.

    Attributes:
        database_project_id: A database it is linked to, which stays.
        into_database_project_id: A database of the same engine in to_workspace. On Postgres and MariaDB, where the project gets
            a user of its own there, it has no user or database named as the project. Empty = the
            destination's database of database_project_id's id and engine, if it has one, else a new one,
            made by the move under that id at that one's size where to_workspace offers it for the engine,
            else at the engine's default.
        empty: True = nothing is copied: the project starts there with an empty database of its own, or, as
            the apps' user, with what a database there holds that it shares (a new one: nothing). A
            MariaDB database with a view, trigger, routine or event made by another account than the
            project's own user, as each in `app` is by the apps' user, cannot be copied: the move is
            undone; start it empty, or make those objects again as the project's own user.
        env_prefix: Where ProjectDependency.env_prefix is empty, as a person wrote the lines of how the project
            signs in to it: the prefix of those lines (e.g. DATABASE for DATABASE_URL), which the
            destination writes anew as a link with that env_prefix writes them, each of its names that
            /.env sets taking the new value, for the database copy_database names. Required there;
            refused elsewhere.
    """

    database_project_id: str = ""
    """A database it is linked to, which stays."""

    into_database_project_id: str = ""
    """A database of the same engine in to_workspace. On Postgres and MariaDB, where the project gets
    a user of its own there, it has no user or database named as the project. Empty = the
    destination's database of database_project_id's id and engine, if it has one, else a new one,
    made by the move under that id at that one's size where to_workspace offers it for the engine,
    else at the engine's default.
    """

    empty: bool = False
    """True = nothing is copied: the project starts there with an empty database of its own, or, as
    the apps' user, with what a database there holds that it shares (a new one: nothing). A
    MariaDB database with a view, trigger, routine or event made by another account than the
    project's own user, as each in `app` is by the apps' user, cannot be copied: the move is
    undone; start it empty, or make those objects again as the project's own user.
    """

    env_prefix: str = ""
    """Where ProjectDependency.env_prefix is empty, as a person wrote the lines of how the project
    signs in to it: the prefix of those lines (e.g. DATABASE for DATABASE_URL), which the
    destination writes anew as a link with that env_prefix writes them, each of its names that
    /.env sets taking the new value, for the database copy_database names. Required there;
    refused elsewhere.
    """

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.database_switch_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> DatabaseSwitch:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.database_switch_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class MoveProjectResponse:
    """
    Attributes:
        operation: The move: finished, or IN_PROGRESS when wait_seconds ran out (then get_operation).
        project: Once the project is in the destination: as it is there, as get_project returns it. A move that
            FAILED after that has it too: it runs there, and its failure says what the source still
            holds. Absent while it runs, and when nothing moved.
        move_message: What changed and what stayed behind, for people: the new hosts, the domains of the person's
            own to point at the destination's hostname, the SSH command.
    """

    operation: Operation | None = None
    """The move: finished, or IN_PROGRESS when wait_seconds ran out (then get_operation)."""

    project: Project | None = None
    """Once the project is in the destination: as it is there, as get_project returns it. A move that
    FAILED after that has it too: it runs there, and its failure says what the source still
    holds. Absent while it runs, and when nothing moved.
    """

    move_message: str = ""
    """What changed and what stayed behind, for people: the new hosts, the domains of the person's
    own to point at the destination's hostname, the SSH command.
    """

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.move_project_response_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> MoveProjectResponse:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.move_project_response_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class ListCommitsResponse:
    """
    Attributes:
        commits: Newest first, at most 30.
        more: Older ones exist: pass the last one's sha as before_commit.
    """

    commits: Sequence[BranchCommit] = ()
    """Newest first, at most 30."""

    more: bool = False
    """Older ones exist: pass the last one's sha as before_commit."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.list_commits_response_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListCommitsResponse:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.list_commits_response_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class BranchCommit:
    """
    Attributes:
        author: The author's GitHub login, else their name. Untrusted.
        commit_time: When it was committed.
        deployed: The project's files are this commit (GithubSource.deployed_commit).
        last_deploy: The newest deploy of it among the operations the machine keeps; its status says how it went.
            Absent = none.
        newest: True = the branch's newest commit that changes the directory, as GitHub answered this call:
            deploying any other turns auto_deploy off (see deploy_project).
    """

    commit: GithubCommit | None = None

    author: str = ""
    """The author's GitHub login, else their name. Untrusted."""

    commit_time: datetime | None = None
    """When it was committed."""

    deployed: bool = False
    """The project's files are this commit (GithubSource.deployed_commit)."""

    last_deploy: Operation | None = None
    """The newest deploy of it among the operations the machine keeps; its status says how it went.
    Absent = none.
    """

    newest: bool = False
    """True = the branch's newest commit that changes the directory, as GitHub answered this call:
    deploying any other turns auto_deploy off (see deploy_project).
    """

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.branch_commit_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> BranchCommit:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.branch_commit_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class ServicesAction:
    """
    Attributes:
        services: Empty = all.
    """

    services: Sequence[str] = ()
    """Empty = all."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.services_action_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ServicesAction:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.services_action_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class RecreateServiceAction:
    """
    Attributes:
        pull_latest_image: True = pull the tag's newest image, or rebuild on the newest base images.
    """

    service: str = ""

    pull_latest_image: bool = False
    """True = pull the tag's newest image, or rebuild on the newest base images."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.recreate_service_action_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RecreateServiceAction:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.recreate_service_action_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class BackUpAction:
    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.back_up_action_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> BackUpAction:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.back_up_action_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class RestoreSnapshotAction:
    """
    Attributes:
        volumes: Existing project: the volumes to replace (≥1); it is backed up first
            (Operation.undo_snapshot_id), stopped and restarted; files stay. Deleted project: files, source
            and volumes return, then it deploys.
    """

    snapshot_id: str = ""

    volumes: Sequence[str] = ()
    """Existing project: the volumes to replace (≥1); it is backed up first
    (Operation.undo_snapshot_id), stopped and restarted; files stay. Deleted project: files, source
    and volumes return, then it deploys.
    """

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.restore_snapshot_action_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RestoreSnapshotAction:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.restore_snapshot_action_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class CancelOperationAction:
    """
    Attributes:
        operation_id: Required.
    """

    operation_id: str = ""
    """Required."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.cancel_operation_action_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CancelOperationAction:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.cancel_operation_action_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class DeleteProjectAction:
    """
    Attributes:
        skip_final_backup: True = no final backup, while backups are on: changes since the newest snapshot are lost.
    """

    skip_final_backup: bool = False
    """True = no final backup, while backups are on: changes since the newest snapshot are lost."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.delete_project_action_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> DeleteProjectAction:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.delete_project_action_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class SetDatabaseSizeAction:
    """
    Attributes:
        memory_limit_bytes: One of Machine.database_engines[].sizes.
    """

    memory_limit_bytes: int = 0
    """One of Machine.database_engines[].sizes."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.set_database_size_action_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> SetDatabaseSizeAction:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.set_database_size_action_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class RunProjectActionResponse:
    """
    Attributes:
        operation: Set when the action runs as an operation: finished, or IN_PROGRESS when wait_seconds ran out
            (then get_operation); for set_source, the deploy it started, if any; for cancel_operation,
            the operation it stopped, if the machine had recorded it (see cancel_operation).
        project: The project as get_project returns it, after the action, or once its operation ended: after
            set_source, its source says what it now is. Absent while the operation runs, and once
            delete_project has deleted it.
        log: The operation's last log lines, unless it SUCCEEDED.
    """

    operation: Operation | None = None
    """Set when the action runs as an operation: finished, or IN_PROGRESS when wait_seconds ran out
    (then get_operation); for set_source, the deploy it started, if any; for cancel_operation,
    the operation it stopped, if the machine had recorded it (see cancel_operation).
    """

    project: Project | None = None
    """The project as get_project returns it, after the action, or once its operation ended: after
    set_source, its source says what it now is. Absent while the operation runs, and once
    delete_project has deleted it.
    """

    log: Sequence[OperationLogLine] = ()
    """The operation's last log lines, unless it SUCCEEDED."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.run_project_action_response_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RunProjectActionResponse:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.run_project_action_response_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class Database:
    """A database project: one service running Postgres, MariaDB or Valkey, whose files the machine
    wrote.

    Attributes:
        major_version: As it was made, e.g. 18.
        server_version: What the server says it runs, e.g. "18.6". Empty = not answering.
        memory_limit_bytes: Its size: its service's `mem_limit` in compose.yaml. run_project_action(set_database_size=)
            changes it.
        data_bytes: Postgres, MariaDB: its databases' size; Valkey: its data in memory. On disk: Project.volumes.
        connections: Open now.
        max_connections: Valkey: maxclients.
        linked_projects: The projects linked to it. Each signs in as the apps' user (connection), but those of
            own_user_projects.
        service: The service of Project.services that runs the database.
        volume: The volume of Project.volumes that holds its data.
        console_command: The console, for OpenTerminal in `service`: psql or mariadb signed in as the superuser, or
            valkey-cli.
        own_user_projects: Of linked_projects, those for which create_project's link_databases (own_user) or move_project
            made a user: each signs in as it, to a database of its own, both named as the project, with
            the password in its /.env. The others sign in as the apps' user, `app` (a Valkey's
            `default`); link_database wrote nothing of how into an app's /.env.
    """

    engine: DatabaseEngine = DatabaseEngine.UNSPECIFIED

    major_version: int = 0
    """As it was made, e.g. 18."""

    server_version: str = ""
    """What the server says it runs, e.g. "18.6". Empty = not answering."""

    memory_limit_bytes: int = 0
    """Its size: its service's `mem_limit` in compose.yaml. run_project_action(set_database_size=)
    changes it.
    """

    data_bytes: int = 0
    """Postgres, MariaDB: its databases' size; Valkey: its data in memory. On disk: Project.volumes."""

    connections: int = 0
    """Open now."""

    max_connections: int = 0
    """Valkey: maxclients."""

    linked_projects: Sequence[str] = ()
    """The projects linked to it. Each signs in as the apps' user (connection), but those of
    own_user_projects.
    """

    connection: DatabaseConnection | None = None

    service: str = ""
    """The service of Project.services that runs the database."""

    volume: str = ""
    """The volume of Project.volumes that holds its data."""

    console_command: Sequence[str] = ()
    """The console, for OpenTerminal in `service`: psql or mariadb signed in as the superuser, or
    valkey-cli.
    """

    own_user_projects: Sequence[str] = ()
    """Of linked_projects, those for which create_project's link_databases (own_user) or move_project
    made a user: each signs in as it, to a database of its own, both named as the project, with
    the password in its /.env. The others sign in as the apps' user, `app` (a Valkey's
    `default`); link_database wrote nothing of how into an app's /.env.
    """

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.database_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Database:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.database_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class DatabaseConnection:
    """How a linked project signs in, as the apps' user.

    Attributes:
        host: The database's project_id.
        user: "app"; Valkey: "default".
        database: "app"; Valkey: "0".
        password: Only with get_project's include_secret_values.
        url: For the app's .env, e.g. DATABASE_URL=<url>. Without include_secret_values, **** stands for
            the password.
        local_url: As url, at localhost (MariaDB's at 127.0.0.1, which a MySQL client does not take for its
            socket): what the SSH tunnel to its service gives (Service.ssh_command).
    """

    host: str = ""
    """The database's project_id."""

    port: int = 0

    user: str = ""
    """"app"; Valkey: "default"."""

    database: str = ""
    """"app"; Valkey: "0"."""

    password: str = ""
    """Only with get_project's include_secret_values."""

    url: str = ""
    """For the app's .env, e.g. DATABASE_URL=<url>. Without include_secret_values, **** stands for
    the password.
    """

    local_url: str = ""
    """As url, at localhost (MariaDB's at 127.0.0.1, which a MySQL client does not take for its
    socket): what the SSH tunnel to its service gives (Service.ssh_command).
    """

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.database_connection_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> DatabaseConnection:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.database_connection_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class DatabaseSummary:
    """A database project in brief (ProjectSummary.database).

    Attributes:
        data_bytes: As in Database.
        linked_projects: As in Database: all but own_user_projects sign in as the apps' user.
        server_version: As in Database: empty = not answering, its figures are zero.
        memory_limit_bytes: Its size, as in Database.
        own_user_projects: Of linked_projects, as in Database.
    """

    engine: DatabaseEngine = DatabaseEngine.UNSPECIFIED

    major_version: int = 0

    data_bytes: int = 0
    """As in Database."""

    connections: int = 0

    linked_projects: Sequence[str] = ()
    """As in Database: all but own_user_projects sign in as the apps' user."""

    server_version: str = ""
    """As in Database: empty = not answering, its figures are zero."""

    memory_limit_bytes: int = 0
    """Its size, as in Database."""

    own_user_projects: Sequence[str] = ()
    """Of linked_projects, as in Database."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.database_summary_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> DatabaseSummary:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.database_summary_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class DatabaseEngineOffer:
    """An engine the machine makes databases of (Machine.database_engines).

    Attributes:
        major_version: The major a new database gets, e.g. 18.
        sizes: Smallest first.
        default_memory_limit_bytes: The size create_database gives when its memory_limit_bytes is 0, unless it copies a snapshot.
        own_users: A project linked with own_user (DatabaseLinkRequest) gets a user and a database of its own in
            one of its databases, so several apps can share one. False = every app signs in as its one
            user, and own_user is refused (ONE_USER).
    """

    engine: DatabaseEngine = DatabaseEngine.UNSPECIFIED

    major_version: int = 0
    """The major a new database gets, e.g. 18."""

    sizes: Sequence[DatabaseSizeChoice] = ()
    """Smallest first."""

    default_memory_limit_bytes: int = 0
    """The size create_database gives when its memory_limit_bytes is 0, unless it copies a snapshot."""

    own_users: bool = False
    """A project linked with own_user (DatabaseLinkRequest) gets a user and a database of its own in
    one of its databases, so several apps can share one. False = every app signs in as its one
    user, and own_user is refused (ONE_USER).
    """

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.database_engine_offer_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> DatabaseEngineOffer:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.database_engine_offer_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class DatabaseSizeChoice:
    """A size a database may take."""

    memory_limit_bytes: int = 0

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.database_size_choice_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> DatabaseSizeChoice:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.database_size_choice_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class LinkDatabaseResponse:
    """
    Attributes:
        project: The database, as get_project returns it.
    """

    project: Project | None = None
    """The database, as get_project returns it."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.link_database_response_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> LinkDatabaseResponse:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.link_database_response_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class CreateDatabaseResponse:
    """As CreateProjectResponse."""

    operation: Operation | None = None

    violations: Sequence[SpecViolation] = ()

    adjustments: Sequence[str] = ()

    project: Project | None = None

    log: Sequence[OperationLogLine] = ()

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.create_database_response_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CreateDatabaseResponse:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.create_database_response_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class SetProjectAlertsResponse:
    """
    Attributes:
        alerts: As changed.
    """

    alerts: ProjectAlerts | None = None
    """As changed."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.set_project_alerts_response_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> SetProjectAlertsResponse:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.set_project_alerts_response_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class SiteCheck:
    """An address of the project the machine opens every minute through its proxy, from inside the
    machine. Down = no connection, a bad certificate, no answer in 10 s, the wrong status, or
    must_contain missing; 3 failures in a row open SITE_DOWN. A password page is passed.

    Attributes:
        host: A Host.host of the project.
        path: "/…", ≤200 chars, a query allowed. Empty = "/".
        expect_status: 100-599. 0 = any status below 500 is up: 401, 404 and redirects too.
        must_contain: ≤100 chars, in the body's first 64 KiB. Empty = not looked for.
    """

    host: str = ""
    """A Host.host of the project."""

    path: str = ""
    """"/…", ≤200 chars, a query allowed. Empty = "/"."""

    expect_status: int = 0
    """100-599. 0 = any status below 500 is up: 401, 404 and redirects too."""

    must_contain: str = ""
    """≤100 chars, in the body's first 64 KiB. Empty = not looked for."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.site_check_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> SiteCheck:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.site_check_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class TrafficRule:
    """Fires when `metric`, over the last window_minutes of the requests `filter` selects, reaches
    `threshold` 2 minutes in a row; clears after 3 below.

    Attributes:
        filter: status_class not taken.
        threshold: A count, a percent (0-100) or ms.
        window_minutes: 1-60. 0 = 5.
        min_requests: Percent and p95: fewer requests in the window leave the rule as it was. ≤10000. 0 = 20.
    """

    metric: TrafficMetric = TrafficMetric.UNSPECIFIED

    filter: HttpTrafficFilter | None = None
    """status_class not taken."""

    threshold: float = 0.0
    """A count, a percent (0-100) or ms."""

    window_minutes: int = 0
    """1-60. 0 = 5."""

    min_requests: int = 0
    """Percent and p95: fewer requests in the window leave the rule as it was. ≤10000. 0 = 20."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.traffic_rule_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> TrafficRule:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.traffic_rule_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class ProjectAlerts:
    """What Pethost watches on a project (set_project_alerts), and how each part stands now. Service
    crashes, running out of memory, failed healthchecks, and failed backups, restores and
    auto-deploys are always watched.

    Attributes:
        checks: Until set: the project's URL at "/" (machine_default); none without a route.
        traffic_rules: Until set: 10 or more 5xx in 5 minutes, of every request (machine_default); none without a
            route.
        off: True = incidents are recorded, nothing is sent.
        mute_end_time: Absent = not muted.
        uptime_percent: Of the time the checks ran in the last 30 days, the share they were up, e.g. 99.97. Absent =
            no check ran.
    """

    checks: Sequence[SiteCheckState] = ()
    """Until set: the project's URL at "/" (machine_default); none without a route."""

    traffic_rules: Sequence[TrafficRuleState] = ()
    """Until set: 10 or more 5xx in 5 minutes, of every request (machine_default); none without a
    route.
    """

    off: bool = False
    """True = incidents are recorded, nothing is sent."""

    mute_end_time: datetime | None = None
    """Absent = not muted."""

    uptime_percent: float | None = None
    """Of the time the checks ran in the last 30 days, the share they were up, e.g. 99.97. Absent =
    no check ran.
    """

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.project_alerts_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ProjectAlerts:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.project_alerts_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class SiteCheckState:
    """
    Attributes:
        machine_default: The default check, as no list was set.
        last_result: Absent = not run yet.
        incident_id: The open incident. Empty = none.
    """

    check: SiteCheck | None = None

    machine_default: bool = False
    """The default check, as no list was set."""

    status: AlertStatus = AlertStatus.UNSPECIFIED

    last_result: SiteCheckResult | None = None
    """Absent = not run yet."""

    incident_id: str = ""
    """The open incident. Empty = none."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.site_check_state_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> SiteCheckState:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.site_check_state_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class SiteCheckResult:
    """
    Attributes:
        status: 0 = no HTTP answer: failure_message says why.
        failure_message: E.g. "connection refused", "status 502", "the text is missing". Empty = up.
    """

    check_time: datetime | None = None

    status: int = 0
    """0 = no HTTP answer: failure_message says why."""

    duration_ms: int = 0

    failure_message: str = ""
    """E.g. "connection refused", "status 502", "the text is missing". Empty = up."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.site_check_result_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> SiteCheckResult:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.site_check_result_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class TrafficRuleState:
    """
    Attributes:
        machine_default: The default rule, as no list was set.
        value: The metric at the last evaluation.
        request_count: In the window then.
        incident_id: The open incident. Empty = none.
    """

    rule: TrafficRule | None = None

    machine_default: bool = False
    """The default rule, as no list was set."""

    status: AlertStatus = AlertStatus.UNSPECIFIED

    value: float = 0.0
    """The metric at the last evaluation."""

    request_count: int = 0
    """In the window then."""

    incident_id: str = ""
    """The open incident. Empty = none."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.traffic_rule_state_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> TrafficRuleState:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.traffic_rule_state_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class Incident:
    """A period during which something of a project needed attention, from its confirmation to its
    end.

    Attributes:
        kind: DEPLOY_CANCELLED opens none.
        service: As in its ProjectProblem.
        check: SITE_DOWN.
        traffic_rule: HTTP_ERRORS, HTTP_SLOW.
        operation_id: DEPLOY_FAILED, BACKUP_FAILED, RESTORE_FAILED.
        resolve_time: When it and every incident joined to it cleared. Absent = open.
        value: HTTP_ERRORS, HTTP_SLOW: the metric at open.
        request_count: HTTP_ERRORS, HTTP_SLOW: the window's requests at open.
        after_operation_id: A deploy, recreate or restore that ran when it opened, or ended ≤30 minutes before: a likely
            cause, undone with deploy_project(rollback_deploy_id=) or an older commit. Empty = none.
        after_operation_end_time: Absent = it was running.
        joined_incident_id: The incident this one is part of: it is told with that one, not on its own. Empty = none.
        quiet_reason: Set = nobody is told of it.
        flapping: True = it went down and up 3 times within an hour; it stands for them all and clears after
            15 clean minutes.
        incident_message: One sentence for people, without a time of day.
        evidence: GetIncident only.
    """

    incident_id: str = ""

    kind: ProjectProblemKind = ProjectProblemKind.UNSPECIFIED
    """DEPLOY_CANCELLED opens none."""

    service: str = ""
    """As in its ProjectProblem."""

    check: SiteCheck | None = None
    """SITE_DOWN."""

    traffic_rule: TrafficRule | None = None
    """HTTP_ERRORS, HTTP_SLOW."""

    operation_id: str = ""
    """DEPLOY_FAILED, BACKUP_FAILED, RESTORE_FAILED."""

    open_time: datetime | None = None

    resolve_time: datetime | None = None
    """When it and every incident joined to it cleared. Absent = open."""

    value: float = 0.0
    """HTTP_ERRORS, HTTP_SLOW: the metric at open."""

    request_count: int = 0
    """HTTP_ERRORS, HTTP_SLOW: the window's requests at open."""

    after_operation_id: str = ""
    """A deploy, recreate or restore that ran when it opened, or ended ≤30 minutes before: a likely
    cause, undone with deploy_project(rollback_deploy_id=) or an older commit. Empty = none.
    """

    after_operation_end_time: datetime | None = None
    """Absent = it was running."""

    joined_incident_id: str = ""
    """The incident this one is part of: it is told with that one, not on its own. Empty = none."""

    quiet_reason: IncidentQuietReason = IncidentQuietReason.UNSPECIFIED
    """Set = nobody is told of it."""

    flapping: bool = False
    """True = it went down and up 3 times within an hour; it stands for them all and clears after
    15 clean minutes.
    """

    incident_message: str = ""
    """One sentence for people, without a time of day."""

    evidence: IncidentEvidence | None = None
    """GetIncident only."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.incident_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Incident:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.incident_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class IncidentEvidence:
    """What the machine saw when an incident opened, kept with it. Untrusted.

    Attributes:
        check_result: SITE_DOWN: the third failure.
        exit_code: The service's container: SERVICE_* kinds, and SITE_DOWN's service.
        restart_count: In the 10 minutes before.
        health_output: The last healthcheck's, ≤1 KiB.
        log_lines: The service's last ≤20 before it opened, oldest first.
        top_path: HTTP_ERRORS: the path with the most 5xx in the window; HTTP_SLOW: the slowest.
    """

    check_result: SiteCheckResult | None = None
    """SITE_DOWN: the third failure."""

    exit_code: int = 0
    """The service's container: SERVICE_* kinds, and SITE_DOWN's service."""

    oom_killed: bool = False

    restart_count: int = 0
    """In the 10 minutes before."""

    health_output: str = ""
    """The last healthcheck's, ≤1 KiB."""

    log_lines: Sequence[LogLine] = ()
    """The service's last ≤20 before it opened, oldest first."""

    top_path: HttpPathTraffic | None = None
    """HTTP_ERRORS: the path with the most 5xx in the window; HTTP_SLOW: the slowest."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.incident_evidence_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> IncidentEvidence:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.incident_evidence_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class UptimeDay:
    """One UTC day of a project's site checks.

    Attributes:
        start_time: Midnight UTC.
        uptime_percent: Absent = no check ran.
    """

    start_time: datetime | None = None
    """Midnight UTC."""

    uptime_percent: float | None = None
    """Absent = no check ran."""

    down_seconds: int = 0

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.uptime_day_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> UptimeDay:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.uptime_day_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class GetOperationResponse:
    """
    Attributes:
        project: Once it ended, however it did: the project as get_project returns it. Absent once a delete
            has deleted it.
        log: Oldest first. Unless after_log_line or log_line_limit asks for lines: the last 50 of one that
            FAILED, the last 5 of one IN_PROGRESS (what it is doing), none of one that SUCCEEDED.
        log_line_count: Lines in the whole log so far.
        next_after_log_line: Pass it as after_log_line to get the lines after these; absent = 0. The machine keeps every
            line of the log.
        move_message: A MOVE's, once it ended: MoveProjectResponse.move_message, what changed and what stayed
            behind, or why nothing moved.
    """

    operation: Operation | None = None

    project: Project | None = None
    """Once it ended, however it did: the project as get_project returns it. Absent once a delete
    has deleted it.
    """

    log: Sequence[OperationLogLine] = ()
    """Oldest first. Unless after_log_line or log_line_limit asks for lines: the last 50 of one that
    FAILED, the last 5 of one IN_PROGRESS (what it is doing), none of one that SUCCEEDED.
    """

    log_line_count: int = 0
    """Lines in the whole log so far."""

    next_after_log_line: int = 0
    """Pass it as after_log_line to get the lines after these; absent = 0. The machine keeps every
    line of the log.
    """

    move_message: str = ""
    """A MOVE's, once it ended: MoveProjectResponse.move_message, what changed and what stayed
    behind, or why nothing moved.
    """

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.get_operation_response_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetOperationResponse:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.get_operation_response_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class OperationLogLine:
    """
    Attributes:
        text: From Compose, BuildKit, restic or the daemon, as LogLine.text is kept; at most 2 KiB, a
            longer line is cut.
    """

    time: datetime | None = None

    text: str = ""
    """From Compose, BuildKit, restic or the daemon, as LogLine.text is kept; at most 2 KiB, a
    longer line is cut.
    """

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.operation_log_line_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> OperationLogLine:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.operation_log_line_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class HttpTrafficFilter:
    """
    Attributes:
        host: As Host.host; a removed host still matches.
        method: E.g. "GET".
        path_contains: Without the query; any case.
        path_pattern: As HttpPathTraffic.path_pattern, e.g. "/recipes/*".
        status_class: 1-5 = a class: 5 = 5xx. 100-599 = one status: 404.
    """

    host: str = ""
    """As Host.host; a removed host still matches."""

    method: str = ""
    """E.g. "GET"."""

    path_contains: str = ""
    """Without the query; any case."""

    path_pattern: str = ""
    """As HttpPathTraffic.path_pattern, e.g. "/recipes/*"."""

    status_class: int = 0
    """1-5 = a class: 5 = 5xx. 100-599 = one status: 404."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.http_traffic_filter_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> HttpTrafficFilter:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.http_traffic_filter_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class QueryHttpTrafficResponse:
    """
    Attributes:
        start_time: The range queried, as the machine resolved it: defaults applied, on its clock.
        oldest_kept_time: Of the oldest request the machine keeps for the project. Absent = none is kept.
        buckets: Oldest first, each bucket_width_seconds wide; one with no request is left out.
        top_paths: The 10 busiest, busiest first.
        newest_sequence: The sequence of the newest request the machine had logged: summary, buckets and top_paths
            count every one up to it, and tail_http_traffic streams the later ones. 0 = none was logged.
        requests: Newest first: those the first page's summary, buckets and top_paths count, up to its
            newest_sequence.
        next_page_token: Empty = no more requests.
        tail_sequence: Where tail_http_traffic goes on from (after_sequence), so it misses no request newer than
            these: newest_sequence, set on a first page with request_limit, empty or not. 0 = the
            machine had logged none, and a tail from 0 starts when it opens.
    """

    start_time: datetime | None = None
    """The range queried, as the machine resolved it: defaults applied, on its clock."""

    end_time: datetime | None = None

    oldest_kept_time: datetime | None = None
    """Of the oldest request the machine keeps for the project. Absent = none is kept."""

    summary: HttpTrafficSummary | None = None

    buckets: Sequence[HttpTrafficBucket] = ()
    """Oldest first, each bucket_width_seconds wide; one with no request is left out."""

    top_paths: Sequence[HttpPathTraffic] = ()
    """The 10 busiest, busiest first."""

    newest_sequence: int = 0
    """The sequence of the newest request the machine had logged: summary, buckets and top_paths
    count every one up to it, and tail_http_traffic streams the later ones. 0 = none was logged.
    """

    requests: Sequence[HttpRequest] = ()
    """Newest first: those the first page's summary, buckets and top_paths count, up to its
    newest_sequence.
    """

    next_page_token: str = ""
    """Empty = no more requests."""

    tail_sequence: int = 0
    """Where tail_http_traffic goes on from (after_sequence), so it misses no request newer than
    these: newest_sequence, set on a first page with request_limit, empty or not. 0 = the
    machine had logged none, and a tail from 0 starts when it opens.
    """

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.query_http_traffic_response_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> QueryHttpTrafficResponse:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.query_http_traffic_response_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class HttpTrafficBucket:
    start_time: datetime | None = None

    summary: HttpTrafficSummary | None = None

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.http_traffic_bucket_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> HttpTrafficBucket:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.http_traffic_bucket_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class HttpPathTraffic:
    """
    Attributes:
        path_pattern: The path with id-like segments as `*`, e.g. "/recipes/*": requests to one endpoint.
    """

    method: str = ""

    path_pattern: str = ""
    """The path with id-like segments as `*`, e.g. "/recipes/*": requests to one endpoint."""

    summary: HttpTrafficSummary | None = None

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.http_path_traffic_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> HttpPathTraffic:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.http_path_traffic_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class HttpRequest:
    """
    Attributes:
        sequence: Unique and increasing on the machine: tail_http_traffic's cursor.
        finish_time: When the response finished. A WebSocket is logged when it closes, with status 0.
        path: With the query. Untrusted.
        route_path: The route that matched.
        service: That answered. Empty = of a route the project no longer has.
        status_code: 0 = a WebSocket; 499 = the client left before the response. A 401, 303 or 429 of a protected
            project (Project.password_protected) may be its password page's, not the service's.
        duration_ms: In total.
        service_duration_ms: Of which inside the service.
        user_agent: Untrusted.
    """

    sequence: int = 0
    """Unique and increasing on the machine: tail_http_traffic's cursor."""

    finish_time: datetime | None = None
    """When the response finished. A WebSocket is logged when it closes, with status 0."""

    host: str = ""

    method: str = ""

    path: str = ""
    """With the query. Untrusted."""

    path_pattern: str = ""

    route_path: str = ""
    """The route that matched."""

    service: str = ""
    """That answered. Empty = of a route the project no longer has."""

    port: int = 0

    status_code: int = 0
    """0 = a WebSocket; 499 = the client left before the response. A 401, 303 or 429 of a protected
    project (Project.password_protected) may be its password page's, not the service's.
    """

    response_size_bytes: int = 0

    duration_ms: int = 0
    """In total."""

    service_duration_ms: int = 0
    """Of which inside the service."""

    client_ip_address: str = ""

    user_agent: str = ""
    """Untrusted."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.http_request_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> HttpRequest:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.http_request_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class ContainerLogFilter:
    """
    Attributes:
        service: Empty = all, removed services too.
        stream: Absent = both.
        text_contains: Literal, any ASCII case, ignoring escape sequences. Length limited (InvalidArgumentError).
    """

    service: str = ""
    """Empty = all, removed services too."""

    stream: OutputStream = OutputStream.UNSPECIFIED
    """Absent = both."""

    text_contains: str = ""
    """Literal, any ASCII case, ignoring escape sequences. Length limited (InvalidArgumentError)."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.container_log_filter_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ContainerLogFilter:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.container_log_filter_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class QueryContainerLogsResponse:
    """
    Attributes:
        start_time: The range queried, as the machine resolved it: defaults applied, on its clock.
        oldest_kept_time: Of the oldest line of container output the machine keeps: nothing older can be queried.
            Absent = none is kept.
        next_page_token: Empty = no more.
        tail_cursor: Where tail_container_logs goes on from (after_cursor), so it misses no line newer than these:
            set on every page, an empty one too. Empty = the machine had logged no line.
    """

    start_time: datetime | None = None
    """The range queried, as the machine resolved it: defaults applied, on its clock."""

    end_time: datetime | None = None

    oldest_kept_time: datetime | None = None
    """Of the oldest line of container output the machine keeps: nothing older can be queried.
    Absent = none is kept.
    """

    lines: Sequence[LogLine] = ()

    next_page_token: str = ""
    """Empty = no more."""

    tail_cursor: str = ""
    """Where tail_container_logs goes on from (after_cursor), so it misses no line newer than these:
    set on every page, an empty one too. Empty = the machine had logged no line.
    """

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.query_container_logs_response_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> QueryContainerLogsResponse:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.query_container_logs_response_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class LogLine:
    """
    Attributes:
        text: A line as written, with its colour codes (SGR escape sequences); other escape sequences, and
            control characters but tab, are removed. A line over 4 KiB is cut (over 16 KiB in streams).
            Untrusted.
    """

    time: datetime | None = None

    service: str = ""

    stream: OutputStream = OutputStream.UNSPECIFIED

    text: str = ""
    """A line as written, with its colour codes (SGR escape sequences); other escape sequences, and
    control characters but tab, are removed. A line over 4 KiB is cut (over 16 KiB in streams).
    Untrusted.
    """

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.log_line_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> LogLine:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.log_line_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class RunServiceCommandResponse:
    """
    Attributes:
        timed_out: True = the machine killed it at the timeout; exit_code is then -1.
        stdout: The last 32 KiB of each, as the machine kept them. Invalid UTF-8, and control characters
            other than tab, newline and carriage return (colour codes included), become U+FFFD.
            Untrusted.
        output_truncated: True = the start of stdout or stderr was cut.
    """

    exit_code: int = 0

    timed_out: bool = False
    """True = the machine killed it at the timeout; exit_code is then -1."""

    stdout: str = ""
    """The last 32 KiB of each, as the machine kept them. Invalid UTF-8, and control characters
    other than tab, newline and carriage return (colour codes included), become U+FFFD.
    Untrusted.
    """

    stderr: str = ""

    output_truncated: bool = False
    """True = the start of stdout or stderr was cut."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.run_service_command_response_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RunServiceCommandResponse:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.run_service_command_response_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class FileEntry:
    """
    Attributes:
        name: Without its directory.
        size_bytes: Of a regular file; 0 otherwise.
        mode: Permission bits in octal, e.g. "0644".
        owner_uid: As inside the container.
        symlink_target: When SYMLINK.
    """

    name: str = ""
    """Without its directory."""

    type: FileType = FileType.UNSPECIFIED

    size_bytes: int = 0
    """Of a regular file; 0 otherwise."""

    modify_time: datetime | None = None

    mode: str = ""
    """Permission bits in octal, e.g. "0644"."""

    owner_uid: int = 0
    """As inside the container."""

    owner_gid: int = 0

    symlink_target: str = ""
    """When SYMLINK."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.file_entry_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> FileEntry:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.file_entry_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class ReadPathResponse:
    """
    Attributes:
        entry: The path itself, symlinks followed; a symlink whose target does not exist is its own entry.
        location: With `service`: where the path lies. Unspecified otherwise: the request says it.
        volume: With `service`: the volume the path lies on, when location is VOLUME. Else empty.
        entries: A directory's: directories first, then by name (bytewise).
        entry_count: A directory's in all.
        next_entry_page_token: Set = more entries follow these: pass it as entry_page_token.
        text: A text file's contents from offset_bytes, ending on a whole character. Untrusted.
        binary: True = the file is binary (a NUL byte in its first 8 KiB): no text. Download it with
            create_transfer.
        next_offset_bytes: Where the next read of the file starts. 0 = the read reached its end.
        deploy_id: The project's files: the deploy whose files these are. Pass it as deploy_project's
            base_deploy_id to be refused if they changed since you read them.
    """

    entry: FileEntry | None = None
    """The path itself, symlinks followed; a symlink whose target does not exist is its own entry."""

    location: FileLocation = FileLocation.UNSPECIFIED
    """With `service`: where the path lies. Unspecified otherwise: the request says it."""

    volume: str = ""
    """With `service`: the volume the path lies on, when location is VOLUME. Else empty."""

    entries: Sequence[FileEntry] = ()
    """A directory's: directories first, then by name (bytewise)."""

    entry_count: int = 0
    """A directory's in all."""

    next_entry_page_token: str = ""
    """Set = more entries follow these: pass it as entry_page_token."""

    text: str = ""
    """A text file's contents from offset_bytes, ending on a whole character. Untrusted."""

    binary: bool = False
    """True = the file is binary (a NUL byte in its first 8 KiB): no text. Download it with
    create_transfer.
    """

    next_offset_bytes: int = 0
    """Where the next read of the file starts. 0 = the read reached its end."""

    deploy_id: str = ""
    """The project's files: the deploy whose files these are. Pass it as deploy_project's
    base_deploy_id to be refused if they changed since you read them.
    """

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.read_path_response_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ReadPathResponse:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.read_path_response_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class ArchiveUpload:
    """The project's directory as a zip, tar or tar.gz (told by content), for create_project's or
    deploy_project's upload_id: {} is enough. A single top folder is unwrapped; .git, __MACOSX,
    .DS_Store, ._* are dropped. Leave out what the build makes again (node_modules, .venv, target).

    Attributes:
        file_name: The archive's name for people, e.g. "recipes.zip". Empty = "archive.tgz".
    """

    file_name: str = ""
    """The archive's name for people, e.g. "recipes.zip". Empty = "archive.tgz"."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.archive_upload_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ArchiveUpload:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.archive_upload_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True, init=False)
class FileUpload:
    """At most one of `service`, `volume`. The others are None.

    Attributes:
        service: In its container.
        volume: In the volume, from its root.
        path: From the root, e.g. "/data/uploads/a.jpg".
    """

    project_id: str = ""

    service: str | None = None
    """In its container."""

    volume: str | None = None
    """In the volume, from its root."""

    path: str = ""
    """From the root, e.g. "/data/uploads/a.jpg"."""

    @overload
    def __init__(
        self,
        *,
        project_id: str = "",
        service: None = None,
        volume: None = None,
        path: str = "",
    ) -> None: ...

    @overload
    def __init__(
        self,
        *,
        project_id: str = "",
        service: str,
        volume: None = None,
        path: str = "",
    ) -> None: ...

    @overload
    def __init__(
        self,
        *,
        project_id: str = "",
        service: None = None,
        volume: str,
        path: str = "",
    ) -> None: ...

    def __init__(
        self,
        *,
        project_id: str = "",
        service: str | None = None,
        volume: str | None = None,
        path: str = "",
    ) -> None:
        _one_of("FileUpload", service=service, volume=volume)
        object.__setattr__(self, "project_id", project_id)
        object.__setattr__(self, "service", service)
        object.__setattr__(self, "volume", volume)
        object.__setattr__(self, "path", path)

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.file_upload_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> FileUpload:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.file_upload_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True, init=False)
class PathDownload:
    """A directory comes as a .tar of what read_path shows; symlinks kept.

    Where the path is. Neither = the project's deployed files.
    At most one of `service`, `volume`. The others are None.

    Attributes:
        service: In its container.
        volume: In the volume, from its root.
        path: From the root. Empty = "/": the whole root.
    """

    project_id: str = ""

    service: str | None = None
    """In its container."""

    volume: str | None = None
    """In the volume, from its root."""

    path: str = ""
    """From the root. Empty = "/": the whole root."""

    @overload
    def __init__(
        self,
        *,
        project_id: str = "",
        service: None = None,
        volume: None = None,
        path: str = "",
    ) -> None: ...

    @overload
    def __init__(
        self,
        *,
        project_id: str = "",
        service: str,
        volume: None = None,
        path: str = "",
    ) -> None: ...

    @overload
    def __init__(
        self,
        *,
        project_id: str = "",
        service: None = None,
        volume: str,
        path: str = "",
    ) -> None: ...

    def __init__(
        self,
        *,
        project_id: str = "",
        service: str | None = None,
        volume: str | None = None,
        path: str = "",
    ) -> None:
        _one_of("PathDownload", service=service, volume=volume)
        object.__setattr__(self, "project_id", project_id)
        object.__setattr__(self, "service", service)
        object.__setattr__(self, "volume", volume)
        object.__setattr__(self, "path", path)

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.path_download_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> PathDownload:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.path_download_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class DatabaseDump:
    """A database project's dump: Postgres's in its custom format, MariaDB's as SQL, Valkey's .rdb.

    Attributes:
        database: Postgres, MariaDB: the database to dump. Empty = "app", the apps'.
    """

    project_id: str = ""

    database: str = ""
    """Postgres, MariaDB: the database to dump. Empty = "app", the apps'."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.database_dump_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> DatabaseDump:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.database_dump_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class CreateTransferResponse:
    """
    Attributes:
        url: On the machine's hostname (Machine.hostname); it works once.
        http_method: "PUT" or "GET".
        expire_time: Start the request before this.
        command: Does it in a shell. upload_archive: packs the current directory and sends it, e.g.
            "tar czf - --exclude=.git --exclude=node_modules . | curl -sS --fail-with-body -T - '<url>'":
            run it in the project's directory (a ready archive: curl --fail-with-body -T <file> '<url>').
            upload_file: "curl -sS --fail-with-body -T '<file>' '<url>'", with your file's path in place
            of its name. download: "curl -sS --fail-with-body -o 'photo.jpg' '<url>'".
        upload_id: upload_archive: for create_project(upload_id=) or deploy_project(upload_id=) once the machine
            answered the PUT with 200.
        replaces: upload_file: a file is at path now; the upload replaces it.
        file_name: download: the name it saves as: a file's own; a directory's ends in ".tar", and "/" is named
            after the project and its service or volume. download_database: "<project_id>-<database>.dump"
            (Postgres), "<project_id>-<database>.sql" (MariaDB) or "<project_id>.rdb". Empty for an
            upload.
        exclude_names: upload_archive: the names `command` leaves out of the archive, wherever they lie in the
            directory. A program that packs the directory itself leaves out the same.
    """

    url: str = ""
    """On the machine's hostname (Machine.hostname); it works once."""

    http_method: str = ""
    """"PUT" or "GET"."""

    expire_time: datetime | None = None
    """Start the request before this."""

    command: str = ""
    """Does it in a shell. upload_archive: packs the current directory and sends it, e.g.
    "tar czf - --exclude=.git --exclude=node_modules . | curl -sS --fail-with-body -T - '<url>'":
    run it in the project's directory (a ready archive: curl --fail-with-body -T <file> '<url>').
    upload_file: "curl -sS --fail-with-body -T '<file>' '<url>'", with your file's path in place
    of its name. download: "curl -sS --fail-with-body -o 'photo.jpg' '<url>'".
    """

    upload_id: str = ""
    """upload_archive: for create_project(upload_id=) or deploy_project(upload_id=) once the machine
    answered the PUT with 200.
    """

    replaces: bool = False
    """upload_file: a file is at path now; the upload replaces it."""

    file_name: str = ""
    """download: the name it saves as: a file's own; a directory's ends in ".tar", and "/" is named
    after the project and its service or volume. download_database: "<project_id>-<database>.dump"
    (Postgres), "<project_id>-<database>.sql" (MariaDB) or "<project_id>.rdb". Empty for an
    upload.
    """

    exclude_names: Sequence[str] = ()
    """upload_archive: the names `command` leaves out of the archive, wherever they lie in the
    directory. A program that packs the directory itself leaves out the same.
    """

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.create_transfer_response_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CreateTransferResponse:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.create_transfer_response_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class ProjectBusy:
    """Detail of an UnavailableError error: an operation, or a short action, holds the project. The
    message says the same in words.

    Attributes:
        operation_id: Empty = a short action, done while its caller waits: call again in a few seconds. Else wait
            for it with get_operation, even while it is still starting; when it is your own
            operation_id, the first call with it is still starting it: call again.
        kind: Unspecified when operation_id is empty.
        start_time: Since when it holds the project.
    """

    operation_id: str = ""
    """Empty = a short action, done while its caller waits: call again in a few seconds. Else wait
    for it with get_operation, even while it is still starting; when it is your own
    operation_id, the first call with it is still starting it: call again.
    """

    kind: OperationKind = OperationKind.UNSPECIFIED
    """Unspecified when operation_id is empty."""

    start_time: datetime | None = None
    """Since when it holds the project."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.project_busy_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ProjectBusy:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.project_busy_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class ProjectChanged:
    """Detail of an AbortedError error: base_deploy_id is not the current deploy: the project was deployed
    since you read it. Read it again (Project.deploy_id) and redo your change on its files.
    """

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.project_changed_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ProjectChanged:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.project_changed_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class MachineUnreachable:
    """Detail of an UnavailableError error: the machine does not answer now, as while it restarts. Call
    again later.

    Attributes:
        since_time: Since when Pethost has not reached it, once that is over 3 minutes: then the person was told
            (Machine.alert_channels). Absent = not known yet.
    """

    since_time: datetime | None = None
    """Since when Pethost has not reached it, once that is over 3 minutes: then the person was told
    (Machine.alert_channels). Absent = not known yet.
    """

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.machine_unreachable_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> MachineUnreachable:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.machine_unreachable_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class DatabaseLinkRefusal:
    """Detail of a FailedPreconditionError error from link_database or create_database: a project of `link`
    cannot be linked to the database. Nothing changed.

    Attributes:
        project_id: The first one refused.
        service: SERVICE_NAME_TAKEN: its service.
        database_project_id: create_project's link_databases: the database refused, of those it names.
    """

    project_id: str = ""
    """The first one refused."""

    reason: DatabaseLinkRefusalReason = DatabaseLinkRefusalReason.UNSPECIFIED

    service: str = ""
    """SERVICE_NAME_TAKEN: its service."""

    database_project_id: str = ""
    """create_project's link_databases: the database refused, of those it names."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.database_link_refusal_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> DatabaseLinkRefusal:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.database_link_refusal_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class DatabaseSizeRefusal:
    """Detail of a FailedPreconditionError error from run_project_action(set_database_size=): the database
    cannot take that size now. Nothing changed.

    Attributes:
        data_bytes: DATA_TOO_LARGE: the Valkey's data in memory.
        keeps_bytes: DATA_TOO_LARGE: what the size keeps, its maxmemory: 70 % of it.
        volume: VOLUME_MOVED: the volume its data is in.
    """

    reason: DatabaseSizeRefusalReason = DatabaseSizeRefusalReason.UNSPECIFIED

    data_bytes: int = 0
    """DATA_TOO_LARGE: the Valkey's data in memory."""

    keeps_bytes: int = 0
    """DATA_TOO_LARGE: what the size keeps, its maxmemory: 70 % of it."""

    volume: str = ""
    """VOLUME_MOVED: the volume its data is in."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.database_size_refusal_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> DatabaseSizeRefusal:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.database_size_refusal_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class NoMachine:
    """Detail of a FailedPreconditionError error: there is no machine to run projects on yet, since the
    caller has no workspace, or the workspace's machine is being prepared.

    Attributes:
        url: Where the person goes on in the browser: for NO_PLAN the page they pay at, for BEING_PREPARED
            the workspace's page, which says it is. An MCP tool leaves it out.
        workspace_id: BEING_PREPARED: the workspace. Empty for NO_PLAN.
    """

    reason: NoMachineReason = NoMachineReason.UNSPECIFIED

    url: str = ""
    """Where the person goes on in the browser: for NO_PLAN the page they pay at, for BEING_PREPARED
    the workspace's page, which says it is. An MCP tool leaves it out.
    """

    workspace_id: str = ""
    """BEING_PREPARED: the workspace. Empty for NO_PLAN."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.no_machine_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> NoMachine:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.no_machine_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class PaymentOverdue:
    """Detail of a FailedPreconditionError error: the workspace's last payment failed, and it stayed
    unpaid past the day its projects were to stop. Its machine is suspended, with every project on
    it stopped, and every call on the workspace is refused until it is paid, which its owner does
    in the workspace's settings in the panel. Still unpaid at end_time, it ends: its machine is deleted with every
    project on it, and its backups are kept for 30 days.

    Attributes:
        url: Where its owner pays, in the browser: the workspace's settings in the panel. An MCP tool
            leaves it out.
    """

    workspace_id: str = ""

    end_time: datetime | None = None

    url: str = ""
    """Where its owner pays, in the browser: the workspace's settings in the panel. An MCP tool
    leaves it out.
    """

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.payment_overdue_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> PaymentOverdue:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.payment_overdue_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class WorkspaceChoice:
    """Detail of an error that needs `workspace`: FailedPreconditionError when the call named none and
    the caller has several, InvalidArgumentError when it named none of theirs. Name one of these, by
    what the person asked for: a project that exists is in those of holding_project; for
    something new, ask the person, showing each one's size and what is free.

    Attributes:
        workspaces: By name, at most 20: list_workspaces lists all.
        total: The workspaces the call may act on (this token's), in all.
        holding_project: The call names a project: the workspaces that have a project of that id, by workspace_id.
        incomplete: As ListWorkspacesResponse's.
    """

    workspaces: Sequence[Workspace] = ()
    """By name, at most 20: list_workspaces lists all."""

    total: int = 0
    """The workspaces the call may act on (this token's), in all."""

    holding_project: Sequence[str] = ()
    """The call names a project: the workspaces that have a project of that id, by workspace_id."""

    incomplete: bool = False
    """As ListWorkspacesResponse's."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.workspace_choice_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> WorkspaceChoice:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.workspace_choice_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class WorkspaceNotGranted:
    """Detail of a PermissionDeniedError error: the account has the workspace `workspace` named (or the
    connection is pinned to), but the person has not let this token reach it; or the call named
    none and the token reaches none of the account's workspaces.

    Attributes:
        workspace_id: The workspace it may not reach: the one named, else the account's only one. Empty = the call
            named none and the account has several.
        url: The panel's page where the person lets the token reach it.
    """

    workspace_id: str = ""
    """The workspace it may not reach: the one named, else the account's only one. Empty = the call
    named none and the account has several.
    """

    url: str = ""
    """The panel's page where the person lets the token reach it."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.workspace_not_granted_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> WorkspaceNotGranted:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.workspace_not_granted_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class ProjectMoved:
    """Detail of a FailedPreconditionError error: the project moved to another workspace (move_project).
    Call there, naming it as `workspace`; ids of operations and snapshots from before stay
    behind.

    Attributes:
        workspace_id: Where the move took it, which answers for it as it is now.
    """

    project_id: str = ""

    workspace_id: str = ""
    """Where the move took it, which answers for it as it is now."""

    workspace_name: str = ""

    move_time: datetime | None = None

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.project_moved_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ProjectMoved:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.project_moved_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True, init=False)
class WatchOperationResponse:
    """At most one of `log`, `finished_operation`. The others are None.

    Attributes:
        finished_operation: Always the last message.
        move_message: With a MOVE's finished_operation: MoveProjectResponse.move_message.
    """

    log: OperationLogLine | None = None

    finished_operation: Operation | None = None
    """Always the last message."""

    move_message: str = ""
    """With a MOVE's finished_operation: MoveProjectResponse.move_message."""

    @overload
    def __init__(
        self,
        *,
        log: None = None,
        finished_operation: None = None,
        move_message: str = "",
    ) -> None: ...

    @overload
    def __init__(
        self,
        *,
        log: OperationLogLine,
        finished_operation: None = None,
        move_message: str = "",
    ) -> None: ...

    @overload
    def __init__(
        self,
        *,
        log: None = None,
        finished_operation: Operation,
        move_message: str = "",
    ) -> None: ...

    def __init__(
        self,
        *,
        log: OperationLogLine | None = None,
        finished_operation: Operation | None = None,
        move_message: str = "",
    ) -> None:
        _one_of("WatchOperationResponse", log=log, finished_operation=finished_operation)
        object.__setattr__(self, "log", log)
        object.__setattr__(self, "finished_operation", finished_operation)
        object.__setattr__(self, "move_message", move_message)

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.watch_operation_response_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> WatchOperationResponse:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.watch_operation_response_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class TailContainerLogsResponse:
    """
    Attributes:
        cursor: To reconnect after this line.
    """

    line: LogLine | None = None

    cursor: str = ""
    """To reconnect after this line."""

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.tail_container_logs_response_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> TailContainerLogsResponse:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.tail_container_logs_response_from_dict(data)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class TailHttpTrafficResponse:
    request: HttpRequest | None = None

    def to_dict(self) -> dict[str, Any]:
        """This message as the API's JSON has it, for `json.dumps`: a key is the API's name of a field, an
        enum its value's full name, a 64-bit integer a string, a time RFC 3339, bytes base64. What is
        absent is left out, a zero where the type has no None too, and an enum's value this version does
        not know is its number.
        """
        from . import _convert

        return _convert.tail_http_traffic_response_to_dict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> TailHttpTrafficResponse:
        """The message the API's JSON says, as `json.loads` read it: what `to_dict` gives, and what the API
        answers over HTTP. A key that is no field of the message is a ValueError, as the API refuses it,
        and so is an enum's name this version does not know; a value that is not of its field's kind is
        a ValueError or a TypeError, an integer out of its kind's range an OverflowError.
        """
        from . import _convert

        return _convert.tail_http_traffic_response_from_dict(data)

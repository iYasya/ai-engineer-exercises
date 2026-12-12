"""The sandbox: a container with no host secrets, a network allowlist and a disposable copy."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol

from issue_to_pr.models import AgentResult, Task


@dataclass(frozen=True, slots=True)
class SandboxConfig:
    """What the container is allowed to see and reach."""

    image: str = "issue-to-pr-agent:latest"
    allowed_hosts: tuple[str, ...] = ("api.anthropic.com",)
    passthrough_env: tuple[str, ...] = ("ANTHROPIC_API_KEY",)
    memory_mb: int = 2048
    timeout_s: float = 600.0


def build_docker_args(
    config: SandboxConfig, *, workdir: str, original_repo: str, host_env: dict[str, str]
) -> list[str]:
    """Return the `docker run` argument list (no shell string).

    Requirements: `--rm`, `--read-only` root with a writable tmpfs, `--cap-drop ALL`,
    `--security-opt no-new-privileges`, memory limit, `workdir` (a disposable copy, never the
    original repo) mounted at `/work`, and only the variables from `config.passthrough_env` taken
    from `host_env` and passed as `-e NAME` (the value is never put on the command line). No
    `--privileged`, no docker socket, no home directory mount. Egress is limited to
    `config.allowed_hosts` (see `egress_rules`). Raise `ValueError` if `workdir` resolves to
    `original_repo` or lies inside it.
    """
    raise NotImplementedError


def egress_rules(config: SandboxConfig) -> list[str]:
    """Return the allowlist lines for the egress proxy or firewall, one host per line.

    Only `config.allowed_hosts`; deny by default. Raise `ValueError` for wildcard-everything
    entries such as `*` or `0.0.0.0/0`."""
    raise NotImplementedError


def make_disposable_copy(source: str, dest_root: str) -> str:
    """Copy the repository at `source` into a fresh directory under `dest_root` and return its
    path. The copy contains no `.env` files and no git remote credentials; the original is never
    modified. Raise `FileNotFoundError` if `source` does not exist."""
    raise NotImplementedError


class Sandbox(Protocol):
    """Where the agent runs. The real one is Docker; tests use `FakeSandbox`."""

    async def run_agent(self, *, workdir: str, prompt: str, timeout_s: float) -> str:
        """Run the agent in the sandbox against `workdir` and return its raw stdout."""
        ...


@dataclass
class FakeSandbox:
    """Test infrastructure, already working: records calls and replays scripted output, or
    raises `TimeoutError` when `hang=True`."""

    stdout: str = ""
    hang: bool = False
    calls: list[tuple[str, str]] = field(default_factory=list)

    async def run_agent(self, *, workdir: str, prompt: str, timeout_s: float) -> str:
        self.calls.append((workdir, prompt))
        if self.hang:
            raise TimeoutError(f"sandbox exceeded {timeout_s}s")
        return self.stdout


def parse_agent_output(stdout: str) -> AgentResult:
    """Parse the JSON the container entrypoint prints (the `AgentResult` fields) into an
    `AgentResult`. Malformed or empty output -> `AgentResult` with `stop_reason="error"`, zero
    cost and no branch; never raises."""
    raise NotImplementedError


async def run_task_in_sandbox(
    task: Task, sandbox: Sandbox, config: SandboxConfig, *, prompt: str, dest_root: str
) -> AgentResult:
    """Host side of one run: `make_disposable_copy(task.repo_path, dest_root)`, then
    `sandbox.run_agent(workdir=<the copy>, ...)` with `config.timeout_s`, then
    `parse_agent_output`; the returned result has `workdir` set to the copy, so the grader can
    find the commit. `task.hidden_tests_path` is never copied into or mounted in the workdir.
    A `TimeoutError` from the sandbox becomes `stop_reason="timeout"`, not an exception.
    """
    raise NotImplementedError

from pathlib import Path

import pytest
from mypy import api as mypy_api

import l2_tasks
from l2_tasks.task4_retry import retry


# A fake function that raises `error` the first `failures` times it is
# called and then returns "ok". `calls` counts how many times it ran, so the
# tests can check how often the decorator called it.
class Flaky:
    def __init__(self, failures: int, error: type[Exception] = ValueError) -> None:
        self.failures = failures
        self.error = error
        self.calls = 0

    def __call__(self) -> str:
        self.calls += 1
        if self.calls <= self.failures:
            raise self.error(f"failure {self.calls}")
        return "ok"


def test_fails_twice_then_returns_on_the_third_attempt() -> None:
    flaky = Flaky(failures=2)

    result = retry(attempts=3, exceptions=(ValueError,))(flaky)()

    assert result == "ok"
    assert flaky.calls == 3


# `retry()` with no arguments must use the defaults from the task:
# three attempts, and only ValueError is retried.
def test_defaults_are_three_attempts_on_value_error() -> None:
    flaky = Flaky(failures=2)
    assert retry()(flaky)() == "ok"
    assert flaky.calls == 3

    other = Flaky(failures=1, error=KeyError)
    with pytest.raises(KeyError):
        retry()(other)()
    assert other.calls == 1


def test_reraises_the_original_error_after_the_last_attempt() -> None:
    flaky = Flaky(failures=3)

    # `pytest.raises` fails the test unless the block raises this exception;
    # `match` is a regex checked against the message, so this must be the
    # ValueError from the last call, not some other error.
    with pytest.raises(ValueError, match="failure 3"):
        retry(attempts=3, exceptions=(ValueError,))(flaky)()

    assert flaky.calls == 3


def test_does_not_retry_other_exceptions() -> None:
    flaky = Flaky(failures=1, error=KeyError)

    with pytest.raises(KeyError):
        retry(attempts=3, exceptions=(ValueError,))(flaky)()

    assert flaky.calls == 1


def test_keeps_the_function_name() -> None:
    @retry(attempts=3, exceptions=(ValueError,))
    def fetch_user(user_id: int) -> str:
        """Return the user's name."""
        return f"user {user_id}"

    assert fetch_user.__name__ == "fetch_user"
    assert fetch_user.__doc__ == "Return the user's name."
    assert fetch_user(7) == "user 7"


# `reveal_type` only exists while mypy checks code, so this test runs mypy
# itself on a small file and reads what it prints. Without ParamSpec the
# decorated function would show up as `def (*Any, **Any) -> Any`.
def test_mypy_sees_the_original_signature(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    snippet = tmp_path / "snippet.py"
    snippet.write_text(
        "from l2_tasks.task4_retry import retry\n"
        "\n"
        "@retry(attempts=3, exceptions=(ValueError,))\n"
        "def greet(name: str, times: int = 1) -> str:\n"
        "    return name * times\n"
        "\n"
        "reveal_type(greet)\n"
    )

    # The package has no `py.typed` marker, so mypy would skip it as an
    # untyped installed package. MYPYPATH makes mypy read it from `src/`.
    src_dir = Path(l2_tasks.__file__).parent.parent
    monkeypatch.setenv("MYPYPATH", str(src_dir))

    stdout, stderr, _exit_status = mypy_api.run(
        ["--strict", "--no-incremental", str(snippet)]
    )

    expected = 'Revealed type is "def (name: str, times: int =) -> str"'
    assert expected in stdout, stdout + stderr

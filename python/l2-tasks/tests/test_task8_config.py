from pathlib import Path

import pytest
from mypy import api as mypy_api

import l2_tasks
from l2_tasks.task8_config import default_profile


def test_default_profile_is_a_plain_dict_at_runtime() -> None:
    # TypedDict exists only for the type checker: at runtime it is a dict.
    profile = default_profile()
    assert type(profile) is dict
    assert profile["subscription"]["plan"] == "professional"
    assert profile["applications"]["email"] == ["send", "receive"]


# A valid config written in a snippet file. Each mypy test below breaks one
# thing in it and checks that mypy reports exactly that problem.
VALID = """\
from l2_tasks.task8_config import ProfileSettings

profile: ProfileSettings = {
    "subscription": {"plan": "free", "price": 0, "trial": True},
    "applications": {"email": ["send"]},
}
plan = profile["subscription"]["plan"]
"""


# Writes `code` to a file and runs `mypy --strict` on it, the same way as
# `uv run mypy --strict` does from the shell. Returns mypy's report.
def run_mypy(code: str, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> str:
    snippet = tmp_path / "snippet.py"
    snippet.write_text(code)
    # The package has no `py.typed` marker, so mypy would skip it as an
    # untyped installed package. MYPYPATH makes mypy read it from `src/`.
    monkeypatch.setenv("MYPYPATH", str(Path(l2_tasks.__file__).parent.parent))
    stdout, stderr, _exit_status = mypy_api.run(
        ["--strict", "--no-incremental", str(snippet)]
    )
    return stdout + stderr


def test_valid_config_passes_mypy(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Without this, the tests below could pass because the snippet is broken
    # in some other way, not because of the mistake each one adds.
    report = run_mypy(VALID, tmp_path, monkeypatch)
    assert "Success: no issues found" in report, report


# (what to replace in VALID, replacement, text that must be in mypy's report)
MISTAKES = {
    "value_not_in_literal": (
        '"plan": "free"',
        '"plan": "premium"',
        "Literal['premium']",
    ),
    "typo_in_key_when_writing": (
        '"trial": True',
        '"trail": True',
        'Extra key "trail" for TypedDict "SubscriptionSettings"',
    ),
    "typo_in_key_when_reading": (
        'profile["subscription"]["plan"]',
        'profile["subscription"]["plna"]',
        'TypedDict "SubscriptionSettings" has no key "plna"',
    ),
    "wrong_value_type": (
        '"price": 0',
        '"price": "0"',
        'TypedDict item "price" has type "int"',
    ),
    "wrong_type_inside_nested_list": (
        '["send"]',
        '["send", 1]',
        'List item 1 has incompatible type "int"; expected "str"',
    ),
}


@pytest.mark.parametrize(
    ("old", "new", "expected"), MISTAKES.values(), ids=MISTAKES.keys()
)
def test_mypy_catches_mistake(
    old: str,
    new: str,
    expected: str,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert VALID.count(old) == 1  # the replacement hits exactly one place
    report = run_mypy(VALID.replace(old, new), tmp_path, monkeypatch)
    assert expected in report, report

"""CLI tests: output to stdout or a file, exit codes 0 / 1 / 2, the installed command."""

from __future__ import annotations

import csv
import io
import json
import subprocess
import sys
from collections.abc import Sequence
from pathlib import Path

import pytest

from log_analyzer.cli import main


def run(argv: Sequence[str]) -> int:
    """The exit code of `main`, whether it returns it or argparse raises SystemExit."""
    try:
        return main(argv)
    except SystemExit as exc:
        return exc.code if isinstance(exc.code, int) else 1


def test_prints_json_by_default(sample_log: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert run([str(sample_log)]) == 0
    out = json.loads(capsys.readouterr().out)
    assert out["total"] == 4
    assert out["malformed"] == 1
    assert out["top_sources"][0] == {"source": "api", "count": 2}


def test_top_limits_sources(sample_log: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert run([str(sample_log), "--top", "1"]) == 0
    assert json.loads(capsys.readouterr().out)["top_sources"] == [{"source": "api", "count": 2}]


def test_format_csv_and_output_file(
    sample_log: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    target = tmp_path / "stats.csv"
    assert run([str(sample_log), "--format", "csv", "--output", str(target)]) == 0
    assert capsys.readouterr().out == ""  # nothing on stdout when --output is given
    rows = list(csv.reader(io.StringIO(target.read_text(encoding="utf-8"))))
    assert rows[0] == ["metric", "key", "value"]
    assert ["total", "", "4"] in rows
    assert ["source", "api", "2"] in rows


def test_missing_file_returns_1_with_message_on_stderr(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    missing = tmp_path / "missing.log"
    assert run([str(missing)]) == 1
    captured = capsys.readouterr()
    assert captured.out == ""
    assert "missing.log" in captured.err


def test_directory_instead_of_file_returns_1(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    assert run([str(tmp_path)]) == 1
    assert capsys.readouterr().err != ""


def test_missing_file_does_not_create_the_output_file(tmp_path: Path) -> None:
    target = tmp_path / "stats.json"
    assert run([str(tmp_path / "missing.log"), "--output", str(target)]) == 1
    assert not target.exists()


@pytest.mark.parametrize(
    "argv",
    [
        ["app.log", "--format", "xml"],
        ["app.log", "--top", "many"],
        [],  # no path
        ["app.log", "--unknown"],
    ],
    ids=["unknown-format", "non-int-top", "no-path", "unknown-flag"],
)
def test_bad_arguments_return_2(argv: list[str], capsys: pytest.CaptureFixture[str]) -> None:
    assert run(argv) == 2
    assert capsys.readouterr().err != ""


def test_installed_command_exit_codes(sample_log: Path, tmp_path: Path) -> None:
    """The `log-analyzer` entry point from pyproject.toml, run as a real process."""
    command = Path(sys.executable).parent / "log-analyzer"
    ok = subprocess.run([command, str(sample_log), "--format", "csv"], capture_output=True)
    missing = subprocess.run([command, str(tmp_path / "nope.log")], capture_output=True)
    bad = subprocess.run([command, str(sample_log), "--format", "xml"], capture_output=True)
    assert (ok.returncode, missing.returncode, bad.returncode) == (0, 1, 2)
    assert ok.stdout.startswith(b"metric,key,value\n")

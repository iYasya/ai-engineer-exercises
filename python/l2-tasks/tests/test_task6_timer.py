import logging
import re
import time
from collections.abc import Callable, Iterator
from contextlib import AbstractContextManager

import pytest

from l2_tasks.task6_timer import Timer, timer

# Both implementations are called the same way, `factory("name")`, and give a
# context manager, so every test runs once for the class and once for the
# function. `ids` names the two runs in the pytest output.
Factory = Callable[[str], AbstractContextManager[object]]
FACTORIES = pytest.mark.parametrize(
    "factory", [Timer, timer], ids=["class", "function"]
)

LOGGER_NAME = "l2_tasks.task6_timer"


# Replaces time.perf_counter with a fake that returns the given values one
# by one, so the measured duration is known exactly instead of "some small
# number". monkeypatch undoes the change after the test.
def fake_clock(monkeypatch: pytest.MonkeyPatch, *values: float) -> None:
    ticks: Iterator[float] = iter(values)
    monkeypatch.setattr(time, "perf_counter", lambda: next(ticks))


@FACTORIES
def test_logs_name_and_duration(
    factory: Factory, caplog: pytest.LogCaptureFixture
) -> None:
    # caplog collects log records; INFO must be enabled for our logger,
    # otherwise logger.info() is filtered out before caplog sees it.
    caplog.set_level(logging.INFO, logger=LOGGER_NAME)

    with factory("load users"):
        pass

    [record] = caplog.records  # exactly one record, or this line fails
    assert record.name == LOGGER_NAME
    assert record.levelno == logging.INFO
    assert re.fullmatch(r"load users took \d+\.\d{3} s", record.getMessage())


@FACTORIES
def test_duration_is_end_minus_start(
    factory: Factory, caplog: pytest.LogCaptureFixture, monkeypatch: pytest.MonkeyPatch
) -> None:
    caplog.set_level(logging.INFO, logger=LOGGER_NAME)
    fake_clock(monkeypatch, 10.0, 11.25)

    with factory("report"):
        pass

    assert caplog.messages == ["report took 1.250 s"]


@FACTORIES
def test_logs_and_reraises_when_block_raises(
    factory: Factory, caplog: pytest.LogCaptureFixture, monkeypatch: pytest.MonkeyPatch
) -> None:
    caplog.set_level(logging.INFO, logger=LOGGER_NAME)
    fake_clock(monkeypatch, 5.0, 5.5)

    # pytest.raises fails the test if no ValueError comes out of the block,
    # so it proves the context manager did not swallow the exception.
    # `match` checks it is our exception, not some other ValueError.
    with pytest.raises(ValueError, match="boom"), factory("import"):
        raise ValueError("boom")

    # ...and the duration was still logged on the way out.
    assert caplog.messages == ["import took 0.500 s"]

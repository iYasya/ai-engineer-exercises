import traceback
from collections.abc import Callable

import pytest

from l2_tasks.task7_errors import (
    AppError,
    NotFound,
    ValidationFailed,
    find_in_dict,
    parse,
)


def test_happy_paths_return_values() -> None:
    assert find_in_dict({"a": "1"}, "a") == "1"
    assert parse("42") == 42


def test_hierarchy() -> None:
    assert issubclass(NotFound, AppError)
    assert issubclass(ValidationFailed, AppError)
    # Siblings, not parent and child: catching one must not catch the other.
    assert not issubclass(NotFound, ValidationFailed)
    assert not issubclass(ValidationFailed, NotFound)


def test_missing_key_raises_not_found_caused_by_key_error() -> None:
    # `as exc_info` keeps the caught exception, so the test can look inside it
    # after the block: exc_info.value is the NotFound instance.
    with pytest.raises(NotFound) as exc_info:
        find_in_dict({"a": "1"}, "missing")

    # The message names the key, so a log line alone says what was missing.
    assert str(exc_info.value) == "key 'missing' not found"
    cause = exc_info.value.__cause__
    assert isinstance(cause, KeyError)
    assert cause.args == ("missing",)  # the original low-level error, untouched


def test_bad_number_raises_validation_failed_caused_by_value_error() -> None:
    with pytest.raises(ValidationFailed) as exc_info:
        parse("abc")

    assert str(exc_info.value) == "invalid integer: 'abc'"
    cause = exc_info.value.__cause__
    assert isinstance(cause, ValueError)
    assert "abc" in str(cause)  # int()'s own message: invalid literal ... 'abc'


# A caller that only knows the base class still catches both errors.
@pytest.mark.parametrize(
    "call",
    [lambda: find_in_dict({}, "x"), lambda: parse("x")],
    ids=["not_found", "validation_failed"],
)
def test_both_are_caught_as_app_error(call: Callable[[], object]) -> None:
    with pytest.raises(AppError):
        call()


def test_traceback_shows_root_cause_as_direct_cause() -> None:
    with pytest.raises(NotFound) as exc_info:
        find_in_dict({}, "missing")

    # The same text Python prints for an uncaught exception.
    text = "".join(traceback.format_exception(exc_info.value))

    # `raise ... from err` links the two with this line; a bare `raise` inside
    # `except` would print "During handling of the above exception, ..." instead.
    assert "The above exception was the direct cause" in text
    assert text.index("KeyError") < text.index("NotFound")  # root cause first
    # from err sets __cause__ and also tells Python not to show __context__
    # as a separate "during handling" chain.
    assert exc_info.value.__suppress_context__

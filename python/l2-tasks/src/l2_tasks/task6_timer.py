import logging
import time
from collections.abc import Iterator
from contextlib import contextmanager
from types import TracebackType
from typing import Self

logger = logging.getLogger(__name__)


class Timer:
    def __init__(self, name: str) -> None:
        self.name = name

    def __enter__(self) -> Self:
        self.start_time = time.perf_counter()
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        end_time = time.perf_counter()
        logger.info("%s took %.3f s", self.name, end_time - self.start_time)


@contextmanager
def timer(name: str) -> Iterator[None]:
    start_time = time.perf_counter()
    try:
        yield
    finally:
        end_time = time.perf_counter()
        logger.info("%s took %.3f s", name, end_time - start_time)

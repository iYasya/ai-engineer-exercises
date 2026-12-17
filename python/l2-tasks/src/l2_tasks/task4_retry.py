from collections.abc import Callable
from functools import wraps


def retry[**P, R](
    attempts: int = 3, exceptions: tuple[type[Exception], ...] = (ValueError,)
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    def decorator(f: Callable[P, R]) -> Callable[P, R]:
        @wraps(f)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            current_attempt = 0
            while current_attempt < attempts:
                try:
                    return f(*args, **kwargs)
                except exceptions:
                    current_attempt = current_attempt + 1
                    if current_attempt >= attempts:
                        raise
            raise AssertionError("unreachable")

        return wrapper

    return decorator

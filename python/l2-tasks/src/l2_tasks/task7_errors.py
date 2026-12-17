class AppError(Exception): ...


class NotFound(AppError): ...


class ValidationFailed(AppError): ...


def find_in_dict(data: dict[str, str], key: str) -> str:
    try:
        return data[key]
    except KeyError as err:
        raise NotFound(f"key {key!r} not found") from err


def parse(value: str) -> int:
    try:
        return int(value)
    except ValueError as err:
        raise ValidationFailed(f"invalid integer: {value!r}") from err

import json
from pathlib import Path
from typing import Any, Protocol, Self, cast, runtime_checkable


class Repository[T](Protocol):
    def add(self, item: T) -> None: ...
    def get(self, index: int) -> T: ...
    def list(self) -> list[T]: ...


@runtime_checkable
class JsonSerializable(Protocol):
    def to_dict(self) -> dict[str, Any]: ...
    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Self: ...


class InMemoryRepository[T]:
    memory_list: list[T]

    def __init__(self) -> None:
        self.memory_list = []

    def add(self, item: T) -> None:
        self.memory_list.append(item)

    def get(self, index: int) -> T:
        return self.memory_list[index]

    def list(self) -> list[T]:
        return self.memory_list.copy()


type JsonValue = JsonSerializable | str | int | float | bool


class JsonFileRepository[T: JsonValue]:
    file_name: str
    item_type: type[T]

    def __init__(self, file_name: str, item_type: type[T]) -> None:
        self.file_name = file_name
        self.item_type = item_type

    def add(self, item: T) -> None:
        data = self.list()
        data.append(item)
        json_str = json.dumps(
            [x.to_dict() if isinstance(x, JsonSerializable) else x for x in data]
        )
        with open(self.file_name, "w", encoding="utf-8") as f:
            f.write(json_str)

    def get(self, index: int) -> T:
        return self.list()[index]

    def list(self) -> list[T]:
        if not Path(self.file_name).exists():
            return []
        with open(self.file_name, encoding="utf-8") as f:
            data: list[Any] = json.load(f)
        if issubclass(self.item_type, JsonSerializable):
            return [self.item_type.from_dict(item) for item in data]
        return cast(list[T], data)

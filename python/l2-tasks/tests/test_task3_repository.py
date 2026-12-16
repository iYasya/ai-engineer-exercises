from dataclasses import dataclass
from pathlib import Path
from typing import Any, Self

import pytest

from l2_tasks.task2_dataclass import Note
from l2_tasks.task3_repository import InMemoryRepository, JsonFileRepository, Repository


# The fixture runs every test that uses it once per value in `params`.
# The return type `Repository[Note]` makes mypy check that each
# implementation matches the protocol.
@pytest.fixture(params=["memory", "json"])
def repo(request: pytest.FixtureRequest, tmp_path: Path) -> Repository[Note]:
    if request.param == "memory":
        return InMemoryRepository[Note]()
    if request.param == "json":
        return JsonFileRepository(str(tmp_path / "notes.json"), Note)
    raise ValueError(f"unknown repository: {request.param}")


def test_add_get_list(repo: Repository[Note]) -> None:
    first = Note(id=1, title="first", tags=["a", "b"])
    second = Note(id=2, title="second")

    assert repo.list() == []

    repo.add(first)
    repo.add(second)

    assert repo.get(0) == first
    assert repo.get(1) == second
    assert repo.list() == [first, second]

    # list() must return a copy: changing it must not change the repository.
    repo.list().clear()
    assert repo.list() == [first, second]


def test_json_repository_keeps_notes_in_the_file(tmp_path: Path) -> None:
    path = str(tmp_path / "notes.json")
    note = Note(id=1, title="first", tags=["a", "b"])

    JsonFileRepository(path, Note).add(note)

    # A new instance has nothing in memory, so it can only see the note
    # if the first one wrote it to the file.
    assert JsonFileRepository(path, Note).list() == [note]


def test_in_memory_repository_works_with_plain_values() -> None:
    repo = InMemoryRepository[int]()

    repo.add(1)
    repo.add(2)

    assert repo.get(1) == 2
    assert repo.list() == [1, 2]


# JsonFileRepository only accepts types that match JsonSerializable, so a
# plain `str` or `int` is rejected by mypy. A second small class shows that
# the repository is not tied to Note.
@dataclass(frozen=True, slots=True)
class Point:
    x: int
    y: int

    def to_dict(self) -> dict[str, Any]:
        return {"x": self.x, "y": self.y}

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Self:
        return cls(x=data["x"], y=data["y"])


def test_json_repository_works_with_another_type(tmp_path: Path) -> None:
    repo = JsonFileRepository(str(tmp_path / "points.json"), Point)

    repo.add(Point(1, 2))
    repo.add(Point(3, 4))

    assert repo.get(1) == Point(3, 4)
    assert repo.list() == [Point(1, 2), Point(3, 4)]


def test_json_repository_works_with_plain_values(tmp_path: Path) -> None:
    path = str(tmp_path / "words.json")
    JsonFileRepository(path, str).add("hello")
    JsonFileRepository(path, str).add("world")

    repo = JsonFileRepository(path, str)

    assert repo.get(1) == "world"
    assert repo.list() == ["hello", "world"]

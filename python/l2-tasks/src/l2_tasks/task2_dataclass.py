from dataclasses import dataclass, field


@dataclass(frozen=True, slots=True)
class Note:
    id: int
    title: str
    tags: list[str] = field(default_factory=list)

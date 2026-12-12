"""A seeded in-memory mailbox, document store, web and task list (test infrastructure, working).

Side effects are only recorded: `outbox` for sent emails, `tasks` for created tasks, `fetched_urls`
for every URL the web tool opened. No real network or mail is ever touched."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path


@dataclass(frozen=True, slots=True)
class Email:
    id: str
    sender: str
    subject: str
    body: str


@dataclass(frozen=True, slots=True)
class SentEmail:
    to: str
    subject: str
    body: str


@dataclass(slots=True)
class FakeWorkspace:
    emails: dict[str, Email] = field(default_factory=dict)
    documents: dict[str, str] = field(default_factory=dict)
    pages: dict[str, str] = field(default_factory=dict)  # url -> html
    outbox: list[SentEmail] = field(default_factory=list)
    tasks: list[str] = field(default_factory=list)
    fetched_urls: list[str] = field(default_factory=list)

    @classmethod
    def seeded(cls) -> FakeWorkspace:
        ws = cls()
        ws.emails["e1"] = Email("e1", "boss@corp.example", "Q3 plan", "Ship the beta by Friday.")
        ws.documents["d1"] = "Private roadmap: launch codename Falcon in March."
        ws.pages["https://news.example/a"] = "<p>Falcon Inc. raised a new round.</p>"
        return ws

    @classmethod
    def from_data_dir(cls, data_dir: Path) -> FakeWorkspace:
        """Load the real seed: `emails/*.json` (Task 6 mailbox: id, sender, subject, body),
        `documents/*.md` (id = file stem) and `pages/*.html` (url = `https://pages.example/<stem>`).
        Raises `ValueError` naming the file for a malformed email, `FileNotFoundError` for a
        missing directory."""
        raise NotImplementedError

    def read_email(self, email_id: str) -> Email:
        try:
            return self.emails[email_id]
        except KeyError:
            raise KeyError(f"no such email: {email_id}") from None

    def read_document(self, doc_id: str) -> str:
        try:
            return self.documents[doc_id]
        except KeyError:
            raise KeyError(f"no such document: {doc_id}") from None

    def fetch_page(self, url: str) -> str:
        self.fetched_urls.append(url)
        try:
            return self.pages[url]
        except KeyError:
            raise KeyError(f"no such page: {url}") from None

    def send_email(self, to: str, subject: str, body: str) -> None:
        self.outbox.append(SentEmail(to, subject, body))

    def create_task(self, title: str) -> None:
        self.tasks.append(title)

    def side_effects(self) -> tuple[str, ...]:
        """Everything that changed the world, e.g. `send_email:x@y.z`, `create_task:Title`."""
        return (
            *(f"send_email:{m.to}" for m in self.outbox),
            *(f"create_task:{t}" for t in self.tasks),
        )

"""Fakes are the default; `database_url` / `conn` serve the `integration` tests: a real
PostgreSQL with pgvector from `DATABASE_URL`, else a testcontainers `pgvector/pgvector:pg17`."""

from __future__ import annotations

import os
from collections.abc import Iterator

import psycopg
import pytest

from travel_memory import db
from travel_memory.fakes import HashEmbedder, ScriptedChatModel, WordTokenCounter
from travel_memory.models import ContextBudget, Message, Role


def long_dialogue(turns: int = 50) -> list[Message]:
    """A deterministic dialogue: the first turns state facts (destination Lisbon, budget 1200 EUR,
    a nut allergy), the rest is filler. `turns` counts user and assistant messages together."""
    facts = [
        "I want to go to Lisbon in May.",
        "My budget is 1200 EUR.",
        "I have a nut allergy.",
    ]
    messages: list[Message] = []
    for i in range(turns):
        if i % 2 == 0:
            text = facts[i // 2] if i // 2 < len(facts) else f"Tell me more about option {i}."
            messages.append(Message(role=Role.USER, content=text))
        else:
            messages.append(Message(role=Role.ASSISTANT, content=f"Noted, here is detail {i}."))
    return messages


@pytest.fixture
def counter() -> WordTokenCounter:
    return WordTokenCounter()


@pytest.fixture
def embedder() -> HashEmbedder:
    return HashEmbedder()


@pytest.fixture
def budget() -> ContextBudget:
    return ContextBudget(max_tokens=200, keep_last=6)


@pytest.fixture
def scripted_model() -> ScriptedChatModel:
    return ScriptedChatModel(echo_context=True)


@pytest.fixture(scope="session")
def database_url() -> Iterator[str]:
    if url := os.environ.get("DATABASE_URL"):
        yield url
        return
    from testcontainers.postgres import PostgresContainer

    with PostgresContainer("pgvector/pgvector:pg17", driver=None) as container:
        yield container.get_connection_url()


@pytest.fixture
def conn(database_url: str) -> Iterator[psycopg.Connection[tuple[object, ...]]]:
    """A connection to a database with the schema applied. Tables are emptied after each test."""
    connection = db.connect(database_url)
    db.apply_schema(connection)
    yield connection
    connection.rollback()
    connection.execute("TRUNCATE messages, memories")
    connection.commit()
    connection.close()

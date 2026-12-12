"""The corpus: FastAPI docs Markdown (`docs/en/docs` in the fastapi repo) split by `##` section.

The Markdown files are a download you make yourself (clone or sparse checkout); nothing here
touches the network. Code identifiers such as `Depends` or `HTTPException` appear verbatim in
these sections, which is what gives BM25 its exact-name wins in the report.
"""

from __future__ import annotations

from pathlib import Path

from semantic_search.models import Document


def split_markdown_sections(path: Path) -> list[Document]:
    """Split one Markdown file into one `Document` per `##` section.

    The id is `<file>#<heading>` (the path relative to the docs root or the file name, and the
    heading text), stable across runs and unique within the file (a repeated heading gets a
    numeric suffix). The text is the heading plus the section body. Text before the first `##`
    becomes a section with the id `<file>#` (the intro) when it is not blank. Headings inside
    fenced code blocks do not start a section. `FileNotFoundError` for a missing path.
    """
    raise NotImplementedError

"""A tiny, deterministic, imbalanced review dataset so tests never download anything.

`raw_reviews` is deliberately dirty (HTML, empty and short texts, duplicates, a near-duplicate
that differs only in case and spacing). `clean_reviews_df` is the same data already clean.
"""

from __future__ import annotations

import pandas as pd
import pytest

from review_classifier.models import LABEL_COLUMN, TEXT_COLUMN

POSITIVE = [
    "great product, works perfectly and arrived early",
    "love it, excellent quality and very comfortable",
    "fantastic value, would happily buy again",
    "really happy with this purchase, five stars",
    "superb build and the battery lasts for days",
    "wonderful service and a lovely finish",
    "does exactly what it promises, very pleased",
    "best purchase this year, highly recommend it",
]
NEGATIVE = [
    "terrible quality, it broke after two days",
    "awful experience, the seller never replied",
    "waste of money, stopped working immediately",
    "very disappointed, nothing like the photos",
    "poor build and the screen is already scratched",
    "do not buy, arrived damaged and late",
]


def _numbered(texts: list[str], label: str, copies: int) -> list[dict[str, str]]:
    # Numbering keeps every row unique, so a stratified split has no accidental duplicates.
    return [
        {TEXT_COLUMN: f"{text} (batch {i})", LABEL_COLUMN: label}
        for i in range(copies)
        for text in texts
    ]


@pytest.fixture
def clean_reviews_df() -> pd.DataFrame:
    """Imbalanced (about 70% positive), 100 unique rows, no markup."""
    rows = _numbered(POSITIVE, "positive", 9)[:70] + _numbered(NEGATIVE, "negative", 6)[:30]
    return pd.DataFrame(rows)


@pytest.fixture
def raw_reviews(clean_reviews_df: pd.DataFrame) -> pd.DataFrame:
    """`clean_reviews_df` plus known dirt: 1 empty, 1 missing, 1 short, 2 exact duplicates,
    1 case/space near-duplicate and 3 rows wrapped in HTML."""
    first = clean_reviews_df.iloc[0][TEXT_COLUMN]
    dirt = [
        {TEXT_COLUMN: "", LABEL_COLUMN: "negative"},
        {TEXT_COLUMN: None, LABEL_COLUMN: "positive"},
        {TEXT_COLUMN: "ok", LABEL_COLUMN: "positive"},
        {TEXT_COLUMN: first, LABEL_COLUMN: "positive"},
        {TEXT_COLUMN: first, LABEL_COLUMN: "positive"},
        {TEXT_COLUMN: f"  {first.upper()}  ", LABEL_COLUMN: "positive"},
        {TEXT_COLUMN: "<p>so <b>bad</b> &amp; slow, never again</p>", LABEL_COLUMN: "negative"},
        {TEXT_COLUMN: "<br/>loved it, <i>truly</i> great quality<br />", LABEL_COLUMN: "positive"},
        {TEXT_COLUMN: "<div>broke on day one, very poor</div>", LABEL_COLUMN: "negative"},
    ]
    return pd.concat([clean_reviews_df, pd.DataFrame(dirt)], ignore_index=True)

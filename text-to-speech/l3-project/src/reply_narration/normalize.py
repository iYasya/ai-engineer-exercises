"""Text normalisation and the pronunciation dictionary."""

from __future__ import annotations

from dataclasses import dataclass, field


def normalize_text(text: str, language: str = "en") -> str:
    """Rewrite text into what should be spoken, in the learner's chosen language.

    Must cover: integers and decimals, amounts with currency ("$1,250.50"), dates, phone numbers
    (read digit groups), and abbreviations ("Dr.", "St.", "etc."). Whitespace is collapsed.
    Idempotent: `normalize_text(normalize_text(x)) == normalize_text(x)`.
    Unsupported `language` is a `ValueError`. Empty input returns an empty string.
    """
    raise NotImplementedError


@dataclass(frozen=True)
class PronunciationDictionary:
    """Domain terms mapped to a spoken respelling, for example `{"SQL": "sequel"}`.

    Matching is case-sensitive on whole words. Longer terms win over their prefixes.
    """

    entries: dict[str, str] = field(default_factory=dict)

    def apply(self, text: str) -> str:
        """Replace every whole-word term with its respelling; text without terms is unchanged."""
        raise NotImplementedError

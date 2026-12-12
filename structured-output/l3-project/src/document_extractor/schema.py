"""The extraction schema. Implement the validator.

`DocumentDraft` (no business rules) is the output format sent to the model: the SDK validates it
inside `messages.parse`, so a rule there would fail before you could see the answer or its usage.
`DocumentData` adds the rules and is validated by your code, which can then ask for a repair.
"""

from __future__ import annotations

import datetime as dt
from decimal import Decimal
from typing import Literal, Self

from pydantic import BaseModel, Field, model_validator

DocumentType = Literal["invoice", "contract", "act", "receipt", "letter", "report", "other"]
CounterpartyRole = Literal["buyer", "seller", "issuer", "recipient", "signatory", "other"]


class Extracted[T](BaseModel):
    """A field the document may not state clearly.

    `value` is `null` when the document does not contain it; `uncertain` is true when the value
    was inferred or is ambiguous. The model must never invent a value to fill the field.
    """

    value: T | None
    uncertain: bool = False


class Amount(BaseModel):
    label: str = Field(description="What the amount is, e.g. 'line item', 'tax', 'total'")
    value: Decimal
    currency: str | None = Field(description="ISO 4217 code, null if not stated")


class Counterparty(BaseModel):
    name: str
    role: CounterpartyRole


class DocumentDraft(BaseModel):
    document_type: Extracted[DocumentType]
    title: Extracted[str]
    date: Extracted[dt.date]
    organisation: Extracted[str] = Field(description="The organisation that issued the document")
    amounts: list[Amount]
    total: Extracted[Decimal]
    counterparties: list[Counterparty]


class DocumentData(DocumentDraft):
    @model_validator(mode="after")
    def check_total(self) -> Self:
        """Business rule: when a total and line items are both present in one currency,
        the line items must add up to the total; otherwise raise `ValueError`."""
        raise NotImplementedError

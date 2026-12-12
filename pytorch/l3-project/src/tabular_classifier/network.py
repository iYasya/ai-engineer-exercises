"""The model."""

from __future__ import annotations

import torch
from torch import nn


class MLP(nn.Module):
    """Fully connected classifier: `Linear -> ReLU -> Dropout` per hidden size, then a final
    `Linear` that returns raw logits of shape `(batch, n_classes)`
    (no softmax; the loss applies it).
    """

    def __init__(
        self,
        n_features: int,
        n_classes: int,
        hidden_sizes: tuple[int, ...],
        dropout: float,
    ) -> None:
        super().__init__()
        raise NotImplementedError

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        raise NotImplementedError

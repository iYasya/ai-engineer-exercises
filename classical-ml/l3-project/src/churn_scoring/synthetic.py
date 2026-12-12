"""A seeded synthetic churn dataset: working test infrastructure, not part of your solution.

It has the traps the project is about: several monthly rows per customer (so plain `KFold`
leaks), a `period` column (so a time holdout exists), a high-cardinality `zip_code`, an ID-like
`account_number` that carries no signal, and a customer-level latent effect.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from churn_scoring.models import RANDOM_STATE


def make_churn_frame(
    n_customers: int = 5000, n_periods: int = 12, seed: int = RANDOM_STATE
) -> pd.DataFrame:
    """One row per customer per period (1..n_periods), columns as in `ColumnSpec` defaults. The
    defaults (5,000 customers x 12 monthly periods) are the project's main input.

    Deterministic for a given `seed`. A few `contract` and `monthly_charges` values are
    missing so the imputers have work to do. `account_number` is unique per customer and
    random with respect to the label.
    """
    rng = np.random.default_rng(seed)
    customers = np.arange(n_customers)
    latent = rng.normal(size=n_customers)  # customer-level effect, shared by all their rows
    zip_pool = np.array([f"Z{i:04d}" for i in range(200)])
    zip_effect = dict(zip(zip_pool, rng.normal(scale=0.7, size=len(zip_pool)), strict=True))
    base = pd.DataFrame(
        {
            "customer_id": customers,
            "account_number": rng.permutation(n_customers) + 100_000,
            "zip_code": rng.choice(zip_pool, size=n_customers),
            "contract": rng.choice(["monthly", "yearly", "two_year"], size=n_customers),
            "payment_method": rng.choice(["card", "transfer", "cash"], size=n_customers),
            "latent": latent,
        }
    )
    frames = []
    for period in range(1, n_periods + 1):
        frame = base.copy()
        frame["period"] = period
        frame["tenure_months"] = rng.integers(1, 72, size=n_customers) + period
        frame["monthly_charges"] = rng.normal(70, 20, size=n_customers).clip(15, None)
        frame["support_tickets"] = rng.poisson(1.0 + (latent > 0.5), size=n_customers)
        frames.append(frame)
    df = pd.concat(frames, ignore_index=True)
    logit = (
        -1.0
        + 0.9 * df["latent"]
        + 0.6 * df["support_tickets"]
        + 0.012 * (df["monthly_charges"] - 70)
        - 0.02 * df["tenure_months"]
        + 0.8 * (df["contract"] == "monthly")
        + df["zip_code"].map(zip_effect)
    )
    df["churned"] = (rng.random(len(df)) < 1 / (1 + np.exp(-logit))).astype(int)
    df = df.drop(columns="latent")
    df.loc[rng.random(len(df)) < 0.03, "monthly_charges"] = np.nan
    df["contract"] = df["contract"].astype("object")
    df.loc[rng.random(len(df)) < 0.02, "contract"] = None
    return df

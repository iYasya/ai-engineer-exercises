from typing import Literal, TypedDict


class SubscriptionSettings(TypedDict):
    plan: Literal["free", "simple", "professional"]
    price: int
    trial: bool


class ProfileSettings(TypedDict):
    subscription: SubscriptionSettings
    applications: dict[str, list[str]]


def default_profile() -> ProfileSettings:
    settings: ProfileSettings = {
        "subscription": {"plan": "professional", "price": 100, "trial": False},
        "applications": {
            "payment": ["charge"],
            "email": ["send", "receive"],
            "reports": ["create", "view", "invite"],
        },
    }
    return settings

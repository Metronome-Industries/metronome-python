# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["RecurringCommitSubscriptionConfig", "ApplySeatIncreaseConfig"]


class ApplySeatIncreaseConfig(BaseModel):
    is_prorated: bool
    """Indicates whether a mid-period seat increase should be prorated."""


class RecurringCommitSubscriptionConfig(BaseModel):
    allocation: Literal["INDIVIDUAL", "POOLED"]

    apply_seat_increase_config: ApplySeatIncreaseConfig

    subscription_id: str

    access_policy: Optional[Literal["BILLING_PERIOD_PAID", "INITIAL_BILLING_PERIOD_PAID_ONLY"]] = None
    """
    Controls when a customer can access recurring commit or credit child balances
    when the attached subscription is payment-gated. `BILLING_PERIOD_PAID` releases
    each balance after payment for its billing period.
    `INITIAL_BILLING_PERIOD_PAID_ONLY` releases all balances after the first
    payment.
    """

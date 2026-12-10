# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = [
    "ContractGetSubscriptionStatusResponse",
    "Data",
    "DataLatestCycleInvoice",
    "DataLatestCycleInvoiceExternalInvoice",
    "DataOpenInvoice",
    "DataOpenInvoiceExternalInvoice",
]


class DataLatestCycleInvoiceExternalInvoice(BaseModel):
    external_status: Literal[
        "DRAFT",
        "FINALIZED",
        "PAID",
        "PARTIALLY_PAID",
        "UNCOLLECTIBLE",
        "VOID",
        "DELETED",
        "PAYMENT_FAILED",
        "INVALID_REQUEST_ERROR",
        "SKIPPED",
        "SENT",
        "QUEUED",
    ]

    billing_provider_error: Optional[str] = None

    invoice_id: Optional[str] = None


class DataLatestCycleInvoice(BaseModel):
    id: str

    end_timestamp: datetime

    external_invoice: Optional[DataLatestCycleInvoiceExternalInvoice] = None

    quantity: float

    start_timestamp: datetime


class DataOpenInvoiceExternalInvoice(BaseModel):
    external_status: Literal[
        "DRAFT",
        "FINALIZED",
        "PAID",
        "PARTIALLY_PAID",
        "UNCOLLECTIBLE",
        "VOID",
        "DELETED",
        "PAYMENT_FAILED",
        "INVALID_REQUEST_ERROR",
        "SKIPPED",
        "SENT",
        "QUEUED",
    ]

    billing_provider_error: Optional[str] = None

    invoice_id: Optional[str] = None


class DataOpenInvoice(BaseModel):
    id: str

    end_timestamp: datetime

    external_invoice: Optional[DataOpenInvoiceExternalInvoice] = None

    quantity: float

    reason: Literal["subscription_cycle", "subscription_quantity_update"]

    start_timestamp: datetime


class Data(BaseModel):
    id: str

    latest_cycle_invoice: Optional[DataLatestCycleInvoice] = None

    open_invoices: List[DataOpenInvoice]

    paid_quantity: float

    status: Literal["NOT_STARTED", "INCOMPLETE", "ACTIVE", "UNPAID", "ENDED"]


class ContractGetSubscriptionStatusResponse(BaseModel):
    data: Data

# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Union, Iterable, Optional
from datetime import datetime
from typing_extensions import Literal, Required, Annotated, TypedDict

from ..._types import SequenceNotStr
from ..._utils import PropertyInfo
from ..shared_params.tier import Tier
from ..shared_params.base_usage_filter import BaseUsageFilter
from ..shared_params.commit_specifier_input import CommitSpecifierInput
from ..shared_params.spend_threshold_configuration import SpendThresholdConfiguration
from ..shared_params.commit_hierarchy_configuration import CommitHierarchyConfiguration
from ..shared_params.prepaid_balance_threshold_configuration import PrepaidBalanceThresholdConfiguration

__all__ = [
    "ContractCreateParams",
    "BillingProviderConfiguration",
    "Commit",
    "CommitAccessSchedule",
    "CommitAccessScheduleScheduleItem",
    "CommitInvoiceSchedule",
    "CommitInvoiceScheduleRecurringSchedule",
    "CommitInvoiceScheduleScheduleItem",
    "CommitSpendTrackerAttributes",
    "Credit",
    "CreditAccessSchedule",
    "CreditAccessScheduleScheduleItem",
    "Discount",
    "DiscountSchedule",
    "DiscountScheduleRecurringSchedule",
    "DiscountScheduleScheduleItem",
    "HierarchyConfiguration",
    "HierarchyConfigurationParent",
    "HierarchyConfigurationParentBehavior",
    "Override",
    "OverrideOverrideSpecifier",
    "OverrideOverwriteRate",
    "OverrideTier",
    "PackageCustomizations",
    "PackageCustomizationsAddCommit",
    "PackageCustomizationsAddCommitAccessSchedule",
    "PackageCustomizationsAddCommitAccessScheduleScheduleItem",
    "PackageCustomizationsAddCommitInvoiceSchedule",
    "PackageCustomizationsAddCommitInvoiceScheduleRecurringSchedule",
    "PackageCustomizationsAddCommitInvoiceScheduleScheduleItem",
    "PackageCustomizationsAddCommitSpendTrackerAttributes",
    "PackageCustomizationsAddCredit",
    "PackageCustomizationsAddCreditAccessSchedule",
    "PackageCustomizationsAddCreditAccessScheduleScheduleItem",
    "PackageCustomizationsAddOverride",
    "PackageCustomizationsAddOverrideOverrideSpecifier",
    "PackageCustomizationsAddOverrideOverwriteRate",
    "PackageCustomizationsAddOverrideTier",
    "PackageCustomizationsAddRecurringCommit",
    "PackageCustomizationsAddRecurringCommitAccessAmount",
    "PackageCustomizationsAddRecurringCommitCommitDuration",
    "PackageCustomizationsAddRecurringCommitInvoiceAmount",
    "PackageCustomizationsAddRecurringCommitProrationRounding",
    "PackageCustomizationsAddRecurringCommitProrationRoundingAccess",
    "PackageCustomizationsAddRecurringCommitProrationRoundingInvoice",
    "PackageCustomizationsAddRecurringCommitSubscriptionConfig",
    "PackageCustomizationsAddRecurringCommitSubscriptionConfigApplySeatIncreaseConfig",
    "PackageCustomizationsAddRecurringCredit",
    "PackageCustomizationsAddRecurringCreditAccessAmount",
    "PackageCustomizationsAddRecurringCreditCommitDuration",
    "PackageCustomizationsAddRecurringCreditProrationRounding",
    "PackageCustomizationsAddRecurringCreditProrationRoundingAccess",
    "PackageCustomizationsAddRecurringCreditSubscriptionConfig",
    "PackageCustomizationsAddRecurringCreditSubscriptionConfigApplySeatIncreaseConfig",
    "PackageCustomizationsAddScheduledCharge",
    "PackageCustomizationsAddScheduledChargeSchedule",
    "PackageCustomizationsAddScheduledChargeScheduleRecurringSchedule",
    "PackageCustomizationsAddScheduledChargeScheduleScheduleItem",
    "PackageCustomizationsAddSpendTracker",
    "PackageCustomizationsAddSpendTrackerApplicableSpendSpecifier",
    "PackageCustomizationsAddSubscription",
    "PackageCustomizationsAddSubscriptionProration",
    "PackageCustomizationsAddSubscriptionProrationRounding",
    "PackageCustomizationsAddSubscriptionSubscriptionRate",
    "PackageCustomizationsAddSubscriptionBillingCycleConfig",
    "PackageCustomizationsAddSubscriptionPaymentGateConfig",
    "PackageCustomizationsAddSubscriptionSeatConfig",
    "PackageCustomizationsModifyRecurringCommit",
    "PackageCustomizationsModifyRecurringCredit",
    "PackageCustomizationsModifySubscription",
    "PackageCustomizationsModifyUsageStatementSchedule",
    "PackageCustomizationsSetBillingProviderConfiguration",
    "ProfessionalService",
    "RecurringCommit",
    "RecurringCommitAccessAmount",
    "RecurringCommitCommitDuration",
    "RecurringCommitInvoiceAmount",
    "RecurringCommitProrationRounding",
    "RecurringCommitProrationRoundingAccess",
    "RecurringCommitProrationRoundingInvoice",
    "RecurringCommitSubscriptionConfig",
    "RecurringCommitSubscriptionConfigApplySeatIncreaseConfig",
    "RecurringCredit",
    "RecurringCreditAccessAmount",
    "RecurringCreditCommitDuration",
    "RecurringCreditProrationRounding",
    "RecurringCreditProrationRoundingAccess",
    "RecurringCreditSubscriptionConfig",
    "RecurringCreditSubscriptionConfigApplySeatIncreaseConfig",
    "ResellerRoyalty",
    "ResellerRoyaltyAwsOptions",
    "ResellerRoyaltyGcpOptions",
    "RevenueSystemConfiguration",
    "ScheduledCharge",
    "ScheduledChargeSchedule",
    "ScheduledChargeScheduleRecurringSchedule",
    "ScheduledChargeScheduleScheduleItem",
    "SpendTracker",
    "SpendTrackerApplicableSpendSpecifier",
    "Subscription",
    "SubscriptionProration",
    "SubscriptionProrationRounding",
    "SubscriptionSubscriptionRate",
    "SubscriptionBillingCycleConfig",
    "SubscriptionPaymentGateConfig",
    "SubscriptionSeatConfig",
    "Transition",
    "TransitionFutureInvoiceBehavior",
    "UsageStatementSchedule",
]


class ContractCreateParams(TypedDict, total=False):
    customer_id: Required[str]

    starting_at: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """inclusive contract start time"""

    allow_subhour_alignment: bool
    """If true, `starting_at` and `ending_before` may fall off an hour boundary (e.g.

    1:30 instead of 1:00). Defaults to false, which requires both to be on an hour
    boundary.
    """

    billing_provider_configuration: BillingProviderConfiguration
    """The billing provider configuration associated with a contract.

    Provide either an ID or the provider and delivery method.
    """

    commits: Iterable[Commit]

    credits: Iterable[Credit]

    custom_fields: Dict[str, str]
    """Custom fields to be added eg. { "key1": "value1", "key2": "value2" }"""

    discounts: Iterable[Discount]
    """This field's availability is dependent on your client's configuration."""

    ending_before: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """exclusive contract end time"""

    hierarchy_configuration: HierarchyConfiguration

    multiplier_override_prioritization: Literal["LOWEST_MULTIPLIER", "EXPLICIT"]
    """
    Defaults to LOWEST_MULTIPLIER, which applies the greatest discount to list
    prices automatically. EXPLICIT prioritization requires specifying priorities for
    each multiplier; the one with the lowest priority value will be prioritized
    first. If tiered overrides are used, prioritization must be explicit.
    """

    name: str

    net_payment_terms_days: float

    netsuite_sales_order_id: str
    """This field's availability is dependent on your client's configuration."""

    overrides: Iterable[Override]

    package_alias: str
    """
    Selects the package linked to the specified alias as of the contract's start
    date. Mutually exclusive with package_id.
    """

    package_customizations: PackageCustomizations
    """
    Adjustments applied on top of the package's baseline configuration when
    provisioning the contract.
    """

    package_id: str
    """
    If provided, provisions a customer on a package instead of creating a
    traditional contract. When specified, only customer_id, starting_at, package_id,
    uniqueness_key, transition, and custom_fields are allowed.
    """

    prepaid_balance_threshold_configuration: PrepaidBalanceThresholdConfiguration

    professional_services: Iterable[ProfessionalService]
    """This field's availability is dependent on your client's configuration."""

    rate_card_alias: str
    """
    Selects the rate card linked to the specified alias as of the contract's start
    date.
    """

    rate_card_id: str

    recurring_commits: Iterable[RecurringCommit]

    recurring_credits: Iterable[RecurringCredit]

    reseller_royalties: Iterable[ResellerRoyalty]
    """This field's availability is dependent on your client's configuration."""

    revenue_system_configuration: RevenueSystemConfiguration
    """The revenue system configuration associated with a contract.

    Provide either an ID or the provider and delivery method.
    """

    salesforce_opportunity_id: str
    """This field's availability is dependent on your client's configuration."""

    scheduled_charges: Iterable[ScheduledCharge]

    scheduled_charges_on_usage_invoices: Literal["ALL"]
    """
    Determines which scheduled and commit charges to consolidate onto the Contract's
    usage invoice. The charge's `timestamp` must match the usage invoice's
    `ending_before` date for consolidation to occur. This field cannot be modified
    after a Contract has been created. If this field is omitted, charges will appear
    on a separate invoice from usage charges.

    For recurring fixed fees, such as a monthly platform fee, use a
    [subscription](/guides/pricing-packaging/subscription/provision-your-customer)
    with `billing_cycle_config.invoice_placement` set to `ON_USAGE_INVOICE` instead
    of recurring scheduled charges with this field set to `ALL`. Metronome
    recalculates a subscription's usage invoice line items from the current contract
    each time it invoices, so the charges stay on the correct usage invoice after
    contract edits such as end date changes or transitions. Use this field for
    one-time scheduled charges and commit purchases, which subscriptions can't
    represent.
    """

    spend_threshold_configuration: SpendThresholdConfiguration

    spend_trackers: Iterable[SpendTracker]
    """Spend trackers to attach to this contract.

    Aliases must be unique within a contract.
    """

    subscriptions: Iterable[Subscription]
    """
    Optional list of
    [subscriptions](https://docs.metronome.com/manage-product-access/create-subscription/)
    to add to the contract.
    """

    total_contract_value: float
    """This field's availability is dependent on your client's configuration."""

    transition: Transition

    uniqueness_key: str
    """Prevents the creation of duplicates.

    If a request to create a record is made with a previously used uniqueness key, a
    new record will not be created and the request will fail with a 409 error.
    """

    usage_filter: BaseUsageFilter

    usage_statement_schedule: UsageStatementSchedule


class BillingProviderConfiguration(TypedDict, total=False):
    """The billing provider configuration associated with a contract.

    Provide either an ID or the provider and delivery method.
    """

    billing_provider: Literal["aws_marketplace", "azure_marketplace", "gcp_marketplace", "stripe", "netsuite"]
    """Do not specify if using billing_provider_configuration_id."""

    billing_provider_configuration_id: str
    """The Metronome ID of the billing provider configuration.

    Use when a customer has multiple configurations with the same billing provider
    and delivery method. Otherwise, specify the billing_provider and
    delivery_method.
    """

    delivery_method: Literal["direct_to_billing_provider", "aws_sqs", "aws_sns"]
    """Do not specify if using billing_provider_configuration_id."""


class CommitAccessScheduleScheduleItem(TypedDict, total=False):
    amount: Required[float]

    ending_before: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """RFC 3339 timestamp (exclusive)"""

    starting_at: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """RFC 3339 timestamp (inclusive)"""


class CommitAccessSchedule(TypedDict, total=False):
    """Required: Schedule for distributing the commit to the customer.

    For "POSTPAID" commits only one schedule item is allowed. Spend access must match the invoice total; quantity access specifies the committed quantity units.
    """

    schedule_items: Required[Iterable[CommitAccessScheduleScheduleItem]]

    access_type: Literal["SPEND", "QUANTITY"]
    """Determines how the balance is drawn down.

    `SPEND` deducts the dollar cost of usage. `QUANTITY` deducts the number of units
    used. Defaults to `SPEND` if omitted.
    """

    credit_type_id: str
    """Defaults to USD (cents) if not passed"""


class CommitInvoiceScheduleRecurringSchedule(TypedDict, total=False):
    """Enter the unit price and quantity for the charge or instead only send the amount.

    If amount is sent, the unit price is assumed to be the amount and quantity is inferred to be 1.
    """

    amount_distribution: Required[Literal["DIVIDED", "DIVIDED_ROUNDED", "EACH"]]

    ending_before: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """RFC 3339 timestamp (exclusive)."""

    frequency: Required[Literal["MONTHLY", "QUARTERLY", "SEMI_ANNUAL", "ANNUAL"]]

    starting_at: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """RFC 3339 timestamp (inclusive)."""

    amount: float
    """Amount for the charge.

    Can be provided instead of unit_price and quantity. If amount is sent, the
    unit_price is assumed to be the amount and quantity is inferred to be 1.
    """

    quantity: float
    """Quantity for the charge.

    Will be multiplied by unit_price to determine the amount and must be specified
    with unit_price. If specified amount cannot be provided.
    """

    unit_price: float
    """Unit price for the charge.

    Will be multiplied by quantity to determine the amount and must be specified
    with quantity. If specified amount cannot be provided.
    """


class CommitInvoiceScheduleScheduleItem(TypedDict, total=False):
    timestamp: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """timestamp of the scheduled event"""

    amount: float
    """Amount for the charge.

    Can be provided instead of unit_price and quantity. If amount is sent, the
    unit_price is assumed to be the amount and quantity is inferred to be 1.
    """

    quantity: float
    """Quantity for the charge.

    Will be multiplied by unit_price to determine the amount and must be specified
    with unit_price. If specified amount cannot be provided.
    """

    unit_price: float
    """Unit price for the charge.

    Will be multiplied by quantity to determine the amount and must be specified
    with quantity. If specified amount cannot be provided.
    """


class CommitInvoiceSchedule(TypedDict, total=False):
    """
    Required for "POSTPAID" commits: one true-up invoice date at or after access ends. Spend totals must match access; quantity commits require quantity_to_fiat_conversion_rate and an explicit fiat invoice total equal to access quantity times the conversion rate. Optional for "PREPAID" commits: if not provided, this will be a "complimentary" commit with no invoice.
    """

    credit_type_id: str
    """Defaults to USD (cents) if not passed."""

    do_not_invoice: bool
    """This field is only applicable to commit invoice schedules.

    If true, this schedule will not generate an invoice.
    """

    quantity_to_fiat_conversion_rate: float
    """Positive conversion rate from unused quantity units to the invoice currency.

    Must be greater than zero; zero-rate postpaid settlement is not supported.
    Required when adding quantity postpaid commits. Specify invoice amount or both
    unit_price and quantity; the invoice total must equal access quantity times this
    rate.
    """

    recurring_schedule: CommitInvoiceScheduleRecurringSchedule
    """Enter the unit price and quantity for the charge or instead only send the
    amount.

    If amount is sent, the unit price is assumed to be the amount and quantity is
    inferred to be 1.
    """

    schedule_items: Iterable[CommitInvoiceScheduleScheduleItem]
    """Either provide amount or provide both unit_price and quantity."""


class CommitSpendTrackerAttributes(TypedDict, total=False):
    """Optional attributes for spend tracker integration. Immutable after creation."""

    counts_as_discounted: Required[bool]
    """
    If true, this commit will be included in spend trackers with discounted set to
    DISCOUNTED_ONLY
    """


class Commit(TypedDict, total=False):
    product_id: Required[str]

    type: Required[Literal["PREPAID", "POSTPAID"]]

    access_schedule: CommitAccessSchedule
    """Required: Schedule for distributing the commit to the customer.

    For "POSTPAID" commits only one schedule item is allowed. Spend access must
    match the invoice total; quantity access specifies the committed quantity units.
    """

    amount: float
    """(DEPRECATED) Use access_schedule and invoice_schedule instead."""

    applicable_product_ids: SequenceNotStr[str]
    """Which products the commit applies to.

    If applicable_product_ids, applicable_product_tags or specifiers are not
    provided, the commit applies to all products.
    """

    applicable_product_tags: SequenceNotStr[str]
    """Which tags the commit applies to.

    If applicable_product_ids, applicable_product_tags or specifiers are not
    provided, the commit applies to all products.
    """

    custom_fields: Dict[str, str]
    """Custom fields to be added eg. { "key1": "value1", "key2": "value2" }"""

    description: str
    """Used only in UI/API. It is not exposed to end customers."""

    hierarchy_configuration: CommitHierarchyConfiguration
    """Optional configuration for commit hierarchy access control"""

    invoice_schedule: CommitInvoiceSchedule
    """
    Required for "POSTPAID" commits: one true-up invoice date at or after access
    ends. Spend totals must match access; quantity commits require
    quantity_to_fiat_conversion_rate and an explicit fiat invoice total equal to
    access quantity times the conversion rate. Optional for "PREPAID" commits: if
    not provided, this will be a "complimentary" commit with no invoice.
    """

    name: str
    """displayed on invoices"""

    netsuite_sales_order_id: str
    """This field's availability is dependent on your client's configuration."""

    priority: float
    """
    If multiple commits are applicable, the one with the lower priority will apply
    first. Defaults to 100 if not specified. To consume credits and commits in
    earliest-expiration-first order, see
    [Controlling the order credits are consumed](https://docs.metronome.com/guides/pricing-packaging/apply-credits-and-commits/prioritization-rules#controlling-the-order-credits-are-consumed).
    """

    rate_type: Literal["COMMIT_RATE", "LIST_RATE"]

    rollover_fraction: float
    """Fraction of unused segments that will be rolled over.

    Must be between 0 and 1. Quantity postpaid commits do not support rollover; omit
    this field or set it to 0.
    """

    specifiers: Iterable[CommitSpecifierInput]
    """
    List of filters that determine what kind of customer usage draws down a commit
    or credit. A customer's usage needs to meet the condition of at least one of the
    specifiers to contribute to a commit's or credit's drawdown. This field cannot
    be used together with `applicable_product_ids` or `applicable_product_tags`.
    """

    spend_tracker_attributes: CommitSpendTrackerAttributes
    """Optional attributes for spend tracker integration. Immutable after creation."""

    temporary_id: str
    """
    A temporary ID for the commit that can be used to reference the commit for
    commit specific overrides.
    """


class CreditAccessScheduleScheduleItem(TypedDict, total=False):
    amount: Required[float]

    ending_before: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """RFC 3339 timestamp (exclusive)"""

    starting_at: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """RFC 3339 timestamp (inclusive)"""


class CreditAccessSchedule(TypedDict, total=False):
    """Schedule for distributing the credit to the customer."""

    schedule_items: Required[Iterable[CreditAccessScheduleScheduleItem]]

    access_type: Literal["SPEND", "QUANTITY"]
    """Determines how the balance is drawn down.

    `SPEND` deducts the dollar cost of usage. `QUANTITY` deducts the number of units
    used. Defaults to `SPEND` if omitted.
    """

    credit_type_id: str
    """Defaults to USD (cents) if not passed"""


class Credit(TypedDict, total=False):
    access_schedule: Required[CreditAccessSchedule]
    """Schedule for distributing the credit to the customer."""

    product_id: Required[str]

    applicable_product_ids: SequenceNotStr[str]
    """Which products the credit applies to.

    If both applicable_product_ids and applicable_product_tags are not provided, the
    credit applies to all products.
    """

    applicable_product_tags: SequenceNotStr[str]
    """Which tags the credit applies to.

    If both applicable_product_ids and applicable_product_tags are not provided, the
    credit applies to all products.
    """

    custom_fields: Dict[str, str]
    """Custom fields to be added eg. { "key1": "value1", "key2": "value2" }"""

    description: str
    """Used only in UI/API. It is not exposed to end customers."""

    hierarchy_configuration: CommitHierarchyConfiguration
    """Optional configuration for credit hierarchy access control"""

    name: str
    """displayed on invoices"""

    netsuite_sales_order_id: str
    """This field's availability is dependent on your client's configuration."""

    priority: float
    """
    If multiple credits are applicable, the one with the lower priority will apply
    first. Defaults to 100 if not specified. To consume credits and commits in
    earliest-expiration-first order, see
    [Controlling the order credits are consumed](https://docs.metronome.com/guides/pricing-packaging/apply-credits-and-commits/prioritization-rules#controlling-the-order-credits-are-consumed).
    """

    rate_type: Literal["COMMIT_RATE", "LIST_RATE"]

    rollover_fraction: float
    """Fraction of unused segments that will be rolled over. Must be between 0 and 1."""

    specifiers: Iterable[CommitSpecifierInput]
    """
    List of filters that determine what kind of customer usage draws down a commit
    or credit. A customer's usage needs to meet the condition of at least one of the
    specifiers to contribute to a commit's or credit's drawdown. This field cannot
    be used together with `applicable_product_ids` or `applicable_product_tags`.
    """


class DiscountScheduleRecurringSchedule(TypedDict, total=False):
    """Enter the unit price and quantity for the charge or instead only send the amount.

    If amount is sent, the unit price is assumed to be the amount and quantity is inferred to be 1.
    """

    amount_distribution: Required[Literal["DIVIDED", "DIVIDED_ROUNDED", "EACH"]]

    ending_before: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """RFC 3339 timestamp (exclusive)."""

    frequency: Required[Literal["MONTHLY", "QUARTERLY", "SEMI_ANNUAL", "ANNUAL"]]

    starting_at: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """RFC 3339 timestamp (inclusive)."""

    amount: float
    """Amount for the charge.

    Can be provided instead of unit_price and quantity. If amount is sent, the
    unit_price is assumed to be the amount and quantity is inferred to be 1.
    """

    quantity: float
    """Quantity for the charge.

    Will be multiplied by unit_price to determine the amount and must be specified
    with unit_price. If specified amount cannot be provided.
    """

    unit_price: float
    """Unit price for the charge.

    Will be multiplied by quantity to determine the amount and must be specified
    with quantity. If specified amount cannot be provided.
    """


class DiscountScheduleScheduleItem(TypedDict, total=False):
    timestamp: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """timestamp of the scheduled event"""

    amount: float
    """Amount for the charge.

    Can be provided instead of unit_price and quantity. If amount is sent, the
    unit_price is assumed to be the amount and quantity is inferred to be 1.
    """

    quantity: float
    """Quantity for the charge.

    Will be multiplied by unit_price to determine the amount and must be specified
    with unit_price. If specified amount cannot be provided.
    """

    unit_price: float
    """Unit price for the charge.

    Will be multiplied by quantity to determine the amount and must be specified
    with quantity. If specified amount cannot be provided.
    """


class DiscountSchedule(TypedDict, total=False):
    """Must provide either schedule_items or recurring_schedule."""

    credit_type_id: str
    """Defaults to USD (cents) if not passed."""

    do_not_invoice: bool
    """This field is only applicable to commit invoice schedules.

    If true, this schedule will not generate an invoice.
    """

    quantity_to_fiat_conversion_rate: float
    """Positive conversion rate from unused quantity units to the invoice currency.

    Must be greater than zero; zero-rate postpaid settlement is not supported.
    Required when adding quantity postpaid commits. Specify invoice amount or both
    unit_price and quantity; the invoice total must equal access quantity times this
    rate.
    """

    recurring_schedule: DiscountScheduleRecurringSchedule
    """Enter the unit price and quantity for the charge or instead only send the
    amount.

    If amount is sent, the unit price is assumed to be the amount and quantity is
    inferred to be 1.
    """

    schedule_items: Iterable[DiscountScheduleScheduleItem]
    """Either provide amount or provide both unit_price and quantity."""


class Discount(TypedDict, total=False):
    product_id: Required[str]

    schedule: Required[DiscountSchedule]
    """Must provide either schedule_items or recurring_schedule."""

    custom_fields: Dict[str, str]
    """Custom fields to be added eg. { "key1": "value1", "key2": "value2" }"""

    name: str
    """displayed on invoices"""

    netsuite_sales_order_id: str
    """This field's availability is dependent on your client's configuration."""


class HierarchyConfigurationParent(TypedDict, total=False):
    contract_id: Required[str]

    customer_id: Required[str]


class HierarchyConfigurationParentBehavior(TypedDict, total=False):
    invoice_consolidation_type: Literal["CONCATENATE", "NONE"]
    """
    Indicates the desired behavior of consolidated invoices generated by the parent
    in a customer hierarchy

    **CONCATENATE**: Statements on the invoices of child customers will be appended
    to the consolidated invoice

    **NONE**: Do not generate consolidated invoices
    """


class HierarchyConfiguration(TypedDict, total=False):
    parent: HierarchyConfigurationParent

    parent_behavior: HierarchyConfigurationParentBehavior

    payer: Literal["SELF", "PARENT"]
    """Indicates which customer should pay for the child's invoice charges

    **SELF**: The child pays for its own invoice charges

    **PARENT**: The parent pays for the child's invoice charges
    """

    usage_statement_behavior: Literal["CONSOLIDATE", "SEPARATE"]
    """
    Indicates the behavior of the child's invoice statements on the parent's
    invoices.

    **CONSOLIDATE**: Child's invoice statements will be added to parent's
    consolidated invoices

    **SEPARATE**: Child's invoice statements will appear not appear on parent's
    consolidated invoices
    """


class OverrideOverrideSpecifier(TypedDict, total=False):
    any_commit_or_credit_ids: SequenceNotStr[str]
    """Can only be used for commit specific overrides.

    Must be used in conjunction with one of `product_id`, `product_tags`,
    `pricing_group_values`, or `presentation_group_values`. Must be used instead of
    both `commit_ids` and `recurring_commit_ids` If provided, the override will
    apply to any specified commit, credit, recurring commit or recurring credit IDs.
    """

    billing_frequency: Literal["MONTHLY", "QUARTERLY", "SEMI_ANNUAL", "ANNUAL", "WEEKLY"]

    commit_ids: SequenceNotStr[str]
    """Can only be used for commit specific overrides.

    Must be used in conjunction with one of `product_id`, `product_tags`,
    `pricing_group_values`, or `presentation_group_values`. If provided, the
    override will only apply to the specified commits. If not provided, the override
    will apply to all commits.
    """

    presentation_group_values: Dict[str, str]
    """A map of group names to values.

    The override will only apply to line items with the specified presentation group
    values.
    """

    pricing_group_values: Dict[str, str]
    """A map of pricing group names to values.

    The override will only apply to products with the specified pricing group
    values.
    """

    product_id: str
    """If provided, the override will only apply to the product with the specified ID."""

    product_tags: SequenceNotStr[str]
    """
    If provided, the override will only apply to products with all the specified
    tags.
    """

    recurring_commit_ids: SequenceNotStr[str]
    """Can only be used for commit specific overrides.

    Must be used in conjunction with one of `product_id`, `product_tags`,
    `pricing_group_values`, or `presentation_group_values`. If provided, the
    override will only apply to commits created by the specified recurring commit
    ids.
    """


class OverrideOverwriteRate(TypedDict, total=False):
    """Required for OVERWRITE type."""

    rate_type: Required[Literal["FLAT", "PERCENTAGE", "SUBSCRIPTION", "TIERED", "TIERED_PERCENTAGE", "CUSTOM"]]

    credit_type_id: str

    custom_rate: Dict[str, object]
    """Only set for CUSTOM rate_type.

    This field is interpreted by custom rate processors.
    """

    is_prorated: bool
    """Default proration configuration.

    Only valid for SUBSCRIPTION rate_type. Must be set to true.
    """

    price: float
    """Default price.

    For FLAT rate_type, this must be >=0. For PERCENTAGE rate_type, this is a
    decimal fraction, e.g. use 0.1 for 10%; this must be >=0 and <=1.
    """

    quantity: float
    """Default quantity. For SUBSCRIPTION rate_type, this must be >=0."""

    tiers: Iterable[Tier]
    """Only set for TIERED rate_type."""


class OverrideTier(TypedDict, total=False):
    multiplier: Required[float]

    size: float


class Override(TypedDict, total=False):
    starting_at: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """RFC 3339 timestamp indicating when the override will start applying (inclusive)"""

    applicable_product_tags: SequenceNotStr[str]
    """tags identifying products whose rates are being overridden.

    Cannot be used in conjunction with override_specifiers.
    """

    ending_before: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """RFC 3339 timestamp indicating when the override will stop applying (exclusive)"""

    entitled: bool

    is_commit_specific: bool
    """Indicates whether the override should only apply to commits.

    Defaults to `false`. If `true` you can specify relevant commits in
    `override_specifiers` by passing `commit_ids`, `recurring_commit_ids`, or
    `any_commit_or_credit_ids`. If you do not specify any of these fields, the
    override will apply when consuming any prepaid commit, postpaid commit, or
    credit
    """

    multiplier: float
    """Required for MULTIPLIER type. Must be >=0."""

    override_specifiers: Iterable[OverrideOverrideSpecifier]
    """Cannot be used in conjunction with product_id or applicable_product_tags.

    If provided, the override will apply to all products with the specified
    specifiers.
    """

    overwrite_rate: OverrideOverwriteRate
    """Required for OVERWRITE type."""

    priority: float
    """Required for EXPLICIT multiplier prioritization scheme and all TIERED overrides.

    Under EXPLICIT prioritization, overwrites are prioritized first, and then tiered
    and multiplier overrides are prioritized by their priority value (lowest first).
    Must be > 0.
    """

    product_id: str
    """ID of the product whose rate is being overridden.

    Cannot be used in conjunction with override_specifiers.
    """

    target: Literal["COMMIT_RATE", "LIST_RATE"]
    """Indicates whether the override applies to commit rates or list rates.

    Can only be used for overrides that have `is_commit_specific` set to `true`.
    Defaults to `"LIST_RATE"`.
    """

    tiers: Iterable[OverrideTier]
    """Required for TIERED type. Must have at least one tier."""

    type: Literal["OVERWRITE", "MULTIPLIER", "TIERED"]
    """Overwrites are prioritized over multipliers and tiered overrides."""


class PackageCustomizationsAddCommitAccessScheduleScheduleItem(TypedDict, total=False):
    amount: Required[float]

    ending_before: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """RFC 3339 timestamp (exclusive)"""

    starting_at: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """RFC 3339 timestamp (inclusive)"""


class PackageCustomizationsAddCommitAccessSchedule(TypedDict, total=False):
    """Required: Schedule for distributing the commit to the customer.

    For "POSTPAID" commits only one schedule item is allowed. Spend access must match the invoice total; quantity access specifies the committed quantity units.
    """

    schedule_items: Required[Iterable[PackageCustomizationsAddCommitAccessScheduleScheduleItem]]

    access_type: Literal["SPEND", "QUANTITY"]
    """Determines how the balance is drawn down.

    `SPEND` deducts the dollar cost of usage. `QUANTITY` deducts the number of units
    used. Defaults to `SPEND` if omitted.
    """

    credit_type_id: str
    """Defaults to USD (cents) if not passed"""


class PackageCustomizationsAddCommitInvoiceScheduleRecurringSchedule(TypedDict, total=False):
    """Enter the unit price and quantity for the charge or instead only send the amount.

    If amount is sent, the unit price is assumed to be the amount and quantity is inferred to be 1.
    """

    amount_distribution: Required[Literal["DIVIDED", "DIVIDED_ROUNDED", "EACH"]]

    ending_before: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """RFC 3339 timestamp (exclusive)."""

    frequency: Required[Literal["MONTHLY", "QUARTERLY", "SEMI_ANNUAL", "ANNUAL"]]

    starting_at: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """RFC 3339 timestamp (inclusive)."""

    amount: float
    """Amount for the charge.

    Can be provided instead of unit_price and quantity. If amount is sent, the
    unit_price is assumed to be the amount and quantity is inferred to be 1.
    """

    quantity: float
    """Quantity for the charge.

    Will be multiplied by unit_price to determine the amount and must be specified
    with unit_price. If specified amount cannot be provided.
    """

    unit_price: float
    """Unit price for the charge.

    Will be multiplied by quantity to determine the amount and must be specified
    with quantity. If specified amount cannot be provided.
    """


class PackageCustomizationsAddCommitInvoiceScheduleScheduleItem(TypedDict, total=False):
    timestamp: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """timestamp of the scheduled event"""

    amount: float
    """Amount for the charge.

    Can be provided instead of unit_price and quantity. If amount is sent, the
    unit_price is assumed to be the amount and quantity is inferred to be 1.
    """

    quantity: float
    """Quantity for the charge.

    Will be multiplied by unit_price to determine the amount and must be specified
    with unit_price. If specified amount cannot be provided.
    """

    unit_price: float
    """Unit price for the charge.

    Will be multiplied by quantity to determine the amount and must be specified
    with quantity. If specified amount cannot be provided.
    """


class PackageCustomizationsAddCommitInvoiceSchedule(TypedDict, total=False):
    """
    Required for "POSTPAID" commits: one true-up invoice date at or after access ends. Spend totals must match access; quantity commits require quantity_to_fiat_conversion_rate and an explicit fiat invoice total equal to access quantity times the conversion rate. Optional for "PREPAID" commits: if not provided, this will be a "complimentary" commit with no invoice.
    """

    credit_type_id: str
    """Defaults to USD (cents) if not passed."""

    do_not_invoice: bool
    """This field is only applicable to commit invoice schedules.

    If true, this schedule will not generate an invoice.
    """

    quantity_to_fiat_conversion_rate: float
    """Positive conversion rate from unused quantity units to the invoice currency.

    Must be greater than zero; zero-rate postpaid settlement is not supported.
    Required when adding quantity postpaid commits. Specify invoice amount or both
    unit_price and quantity; the invoice total must equal access quantity times this
    rate.
    """

    recurring_schedule: PackageCustomizationsAddCommitInvoiceScheduleRecurringSchedule
    """Enter the unit price and quantity for the charge or instead only send the
    amount.

    If amount is sent, the unit price is assumed to be the amount and quantity is
    inferred to be 1.
    """

    schedule_items: Iterable[PackageCustomizationsAddCommitInvoiceScheduleScheduleItem]
    """Either provide amount or provide both unit_price and quantity."""


class PackageCustomizationsAddCommitSpendTrackerAttributes(TypedDict, total=False):
    """Optional attributes for spend tracker integration. Immutable after creation."""

    counts_as_discounted: Required[bool]
    """
    If true, this commit will be included in spend trackers with discounted set to
    DISCOUNTED_ONLY
    """


class PackageCustomizationsAddCommit(TypedDict, total=False):
    product_id: Required[str]

    type: Required[Literal["PREPAID", "POSTPAID"]]

    access_schedule: PackageCustomizationsAddCommitAccessSchedule
    """Required: Schedule for distributing the commit to the customer.

    For "POSTPAID" commits only one schedule item is allowed. Spend access must
    match the invoice total; quantity access specifies the committed quantity units.
    """

    amount: float
    """(DEPRECATED) Use access_schedule and invoice_schedule instead."""

    applicable_product_ids: SequenceNotStr[str]
    """Which products the commit applies to.

    If applicable_product_ids, applicable_product_tags or specifiers are not
    provided, the commit applies to all products.
    """

    applicable_product_tags: SequenceNotStr[str]
    """Which tags the commit applies to.

    If applicable_product_ids, applicable_product_tags or specifiers are not
    provided, the commit applies to all products.
    """

    custom_fields: Dict[str, str]
    """Custom fields to be added eg. { "key1": "value1", "key2": "value2" }"""

    description: str
    """Used only in UI/API. It is not exposed to end customers."""

    hierarchy_configuration: CommitHierarchyConfiguration
    """Optional configuration for commit hierarchy access control"""

    invoice_schedule: PackageCustomizationsAddCommitInvoiceSchedule
    """
    Required for "POSTPAID" commits: one true-up invoice date at or after access
    ends. Spend totals must match access; quantity commits require
    quantity_to_fiat_conversion_rate and an explicit fiat invoice total equal to
    access quantity times the conversion rate. Optional for "PREPAID" commits: if
    not provided, this will be a "complimentary" commit with no invoice.
    """

    name: str
    """displayed on invoices"""

    netsuite_sales_order_id: str
    """This field's availability is dependent on your client's configuration."""

    priority: float
    """
    If multiple commits are applicable, the one with the lower priority will apply
    first. Defaults to 100 if not specified. To consume credits and commits in
    earliest-expiration-first order, see
    [Controlling the order credits are consumed](https://docs.metronome.com/guides/pricing-packaging/apply-credits-and-commits/prioritization-rules#controlling-the-order-credits-are-consumed).
    """

    rate_type: Literal["COMMIT_RATE", "LIST_RATE"]

    rollover_fraction: float
    """Fraction of unused segments that will be rolled over.

    Must be between 0 and 1. Quantity postpaid commits do not support rollover; omit
    this field or set it to 0.
    """

    specifiers: Iterable[CommitSpecifierInput]
    """
    List of filters that determine what kind of customer usage draws down a commit
    or credit. A customer's usage needs to meet the condition of at least one of the
    specifiers to contribute to a commit's or credit's drawdown. This field cannot
    be used together with `applicable_product_ids` or `applicable_product_tags`.
    """

    spend_tracker_attributes: PackageCustomizationsAddCommitSpendTrackerAttributes
    """Optional attributes for spend tracker integration. Immutable after creation."""

    temporary_id: str
    """
    A temporary ID for the commit that can be used to reference the commit for
    commit specific overrides.
    """


class PackageCustomizationsAddCreditAccessScheduleScheduleItem(TypedDict, total=False):
    amount: Required[float]

    ending_before: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """RFC 3339 timestamp (exclusive)"""

    starting_at: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """RFC 3339 timestamp (inclusive)"""


class PackageCustomizationsAddCreditAccessSchedule(TypedDict, total=False):
    """Schedule for distributing the credit to the customer."""

    schedule_items: Required[Iterable[PackageCustomizationsAddCreditAccessScheduleScheduleItem]]

    access_type: Literal["SPEND", "QUANTITY"]
    """Determines how the balance is drawn down.

    `SPEND` deducts the dollar cost of usage. `QUANTITY` deducts the number of units
    used. Defaults to `SPEND` if omitted.
    """

    credit_type_id: str
    """Defaults to USD (cents) if not passed"""


class PackageCustomizationsAddCredit(TypedDict, total=False):
    access_schedule: Required[PackageCustomizationsAddCreditAccessSchedule]
    """Schedule for distributing the credit to the customer."""

    product_id: Required[str]

    applicable_product_ids: SequenceNotStr[str]
    """Which products the credit applies to.

    If both applicable_product_ids and applicable_product_tags are not provided, the
    credit applies to all products.
    """

    applicable_product_tags: SequenceNotStr[str]
    """Which tags the credit applies to.

    If both applicable_product_ids and applicable_product_tags are not provided, the
    credit applies to all products.
    """

    custom_fields: Dict[str, str]
    """Custom fields to be added eg. { "key1": "value1", "key2": "value2" }"""

    description: str
    """Used only in UI/API. It is not exposed to end customers."""

    hierarchy_configuration: CommitHierarchyConfiguration
    """Optional configuration for credit hierarchy access control"""

    name: str
    """displayed on invoices"""

    netsuite_sales_order_id: str
    """This field's availability is dependent on your client's configuration."""

    priority: float
    """
    If multiple credits are applicable, the one with the lower priority will apply
    first. Defaults to 100 if not specified. To consume credits and commits in
    earliest-expiration-first order, see
    [Controlling the order credits are consumed](https://docs.metronome.com/guides/pricing-packaging/apply-credits-and-commits/prioritization-rules#controlling-the-order-credits-are-consumed).
    """

    rate_type: Literal["COMMIT_RATE", "LIST_RATE"]

    rollover_fraction: float
    """Fraction of unused segments that will be rolled over. Must be between 0 and 1."""

    specifiers: Iterable[CommitSpecifierInput]
    """
    List of filters that determine what kind of customer usage draws down a commit
    or credit. A customer's usage needs to meet the condition of at least one of the
    specifiers to contribute to a commit's or credit's drawdown. This field cannot
    be used together with `applicable_product_ids` or `applicable_product_tags`.
    """


class PackageCustomizationsAddOverrideOverrideSpecifier(TypedDict, total=False):
    any_commit_or_credit_ids: SequenceNotStr[str]
    """Can only be used for commit specific overrides.

    Must be used in conjunction with one of `product_id`, `product_tags`,
    `pricing_group_values`, or `presentation_group_values`. Must be used instead of
    both `commit_ids` and `recurring_commit_ids` If provided, the override will
    apply to any specified commit, credit, recurring commit or recurring credit IDs.
    """

    billing_frequency: Literal["MONTHLY", "QUARTERLY", "SEMI_ANNUAL", "ANNUAL", "WEEKLY"]

    commit_ids: SequenceNotStr[str]
    """Can only be used for commit specific overrides.

    Must be used in conjunction with one of `product_id`, `product_tags`,
    `pricing_group_values`, or `presentation_group_values`. If provided, the
    override will only apply to the specified commits. If not provided, the override
    will apply to all commits.
    """

    presentation_group_values: Dict[str, str]
    """A map of group names to values.

    The override will only apply to line items with the specified presentation group
    values.
    """

    pricing_group_values: Dict[str, str]
    """A map of pricing group names to values.

    The override will only apply to products with the specified pricing group
    values.
    """

    product_id: str
    """If provided, the override will only apply to the product with the specified ID."""

    product_tags: SequenceNotStr[str]
    """
    If provided, the override will only apply to products with all the specified
    tags.
    """

    recurring_commit_ids: SequenceNotStr[str]
    """Can only be used for commit specific overrides.

    Must be used in conjunction with one of `product_id`, `product_tags`,
    `pricing_group_values`, or `presentation_group_values`. If provided, the
    override will only apply to commits created by the specified recurring commit
    ids.
    """

    template_any_commit_or_credit_ids: SequenceNotStr[str]
    """Can only be used for commit specific overrides.

    Commits, credits, recurring commits, or recurring credits defined on the
    package, by the `id` of each template returned by getPackage. Each is resolved
    to the term the package creates on this contract and applied like
    `any_commit_or_credit_ids`. Cannot be combined with `commit_ids`,
    `template_commit_ids`, `recurring_commit_ids`, or
    `template_recurring_commit_ids`.
    """

    template_commit_ids: SequenceNotStr[str]
    """Can only be used for commit specific overrides.

    Commits defined on the package, by the `id` of each commit template returned by
    getPackage. Each is resolved to the commit the package creates on this contract
    and applied like `commit_ids`; credits must use
    `template_any_commit_or_credit_ids`.
    """

    template_recurring_commit_ids: SequenceNotStr[str]
    """Can only be used for commit specific overrides.

    Recurring commits defined on the package, by the `id` of each recurring commit
    template returned by getPackage. Each is resolved to the recurring commit the
    package creates on this contract and applied like `recurring_commit_ids`;
    recurring credits must use `template_any_commit_or_credit_ids`.
    """


class PackageCustomizationsAddOverrideOverwriteRate(TypedDict, total=False):
    """Required for OVERWRITE type."""

    rate_type: Required[Literal["FLAT", "PERCENTAGE", "SUBSCRIPTION", "TIERED", "TIERED_PERCENTAGE", "CUSTOM"]]

    credit_type_id: str

    custom_rate: Dict[str, object]
    """Only set for CUSTOM rate_type.

    This field is interpreted by custom rate processors.
    """

    is_prorated: bool
    """Default proration configuration.

    Only valid for SUBSCRIPTION rate_type. Must be set to true.
    """

    price: float
    """Default price.

    For FLAT rate_type, this must be >=0. For PERCENTAGE rate_type, this is a
    decimal fraction, e.g. use 0.1 for 10%; this must be >=0 and <=1.
    """

    quantity: float
    """Default quantity. For SUBSCRIPTION rate_type, this must be >=0."""

    tiers: Iterable[Tier]
    """Only set for TIERED rate_type."""


class PackageCustomizationsAddOverrideTier(TypedDict, total=False):
    multiplier: Required[float]

    size: float


class PackageCustomizationsAddOverride(TypedDict, total=False):
    starting_at: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """RFC 3339 timestamp indicating when the override will start applying (inclusive)"""

    applicable_product_tags: SequenceNotStr[str]
    """tags identifying products whose rates are being overridden.

    Cannot be used in conjunction with override_specifiers.
    """

    ending_before: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """RFC 3339 timestamp indicating when the override will stop applying (exclusive)"""

    entitled: bool

    is_commit_specific: bool
    """Indicates whether the override should only apply to commits.

    Defaults to `false`. If `true` you can specify relevant commits in
    `override_specifiers` by passing `commit_ids`, `recurring_commit_ids`, or
    `any_commit_or_credit_ids`. If you do not specify any of these fields, the
    override will apply when consuming any prepaid commit, postpaid commit, or
    credit
    """

    multiplier: float
    """Required for MULTIPLIER type. Must be >=0."""

    override_specifiers: Iterable[PackageCustomizationsAddOverrideOverrideSpecifier]
    """Cannot be used in conjunction with product_id or applicable_product_tags.

    If provided, the override will apply to all products with the specified
    specifiers.
    """

    overwrite_rate: PackageCustomizationsAddOverrideOverwriteRate
    """Required for OVERWRITE type."""

    priority: float
    """Required for EXPLICIT multiplier prioritization scheme and all TIERED overrides.

    Under EXPLICIT prioritization, overwrites are prioritized first, and then tiered
    and multiplier overrides are prioritized by their priority value (lowest first).
    Must be > 0.
    """

    product_id: str
    """ID of the product whose rate is being overridden.

    Cannot be used in conjunction with override_specifiers.
    """

    target: Literal["COMMIT_RATE", "LIST_RATE"]
    """Indicates whether the override applies to commit rates or list rates.

    Can only be used for overrides that have `is_commit_specific` set to `true`.
    Defaults to `"LIST_RATE"`.
    """

    tiers: Iterable[PackageCustomizationsAddOverrideTier]
    """Required for TIERED type. Must have at least one tier."""

    type: Literal["OVERWRITE", "MULTIPLIER", "TIERED"]
    """Overwrites are prioritized over multipliers and tiered overrides."""


class PackageCustomizationsAddRecurringCommitAccessAmount(TypedDict, total=False):
    """The amount of commit to grant."""

    unit_price: Required[float]

    access_type: Literal["SPEND", "QUANTITY"]
    """Indicates how the balance of child commits is drawn down.

    `SPEND` deducts the dollar cost of usage. `QUANTITY` deducts the number of units
    used.
    """

    credit_type_id: str
    """Defaults to USD (cents) if not passed"""

    quantity: float
    """
    This field is required unless a subscription is attached via
    `subscription_config`.
    """


class PackageCustomizationsAddRecurringCommitCommitDuration(TypedDict, total=False):
    """Defines the length of the access schedule for each created commit/credit.

    The value represents the number of units. Unit defaults to "PERIODS", where the length of a period is determined by the recurrence_frequency.
    """

    value: Required[float]

    unit: Literal["PERIODS"]


class PackageCustomizationsAddRecurringCommitInvoiceAmount(TypedDict, total=False):
    """The amount the customer should be billed for the commit. Not required."""

    credit_type_id: Required[str]

    quantity: Required[float]

    unit_price: Required[float]


class PackageCustomizationsAddRecurringCommitProrationRoundingAccess(TypedDict, total=False):
    decimal_places: Required[float]
    """Number of decimal places to round to.

    Applied directly to the stored monetary representation. Negative values round to
    powers of 10 (e.g., -2 rounds to nearest 100 in the stored unit. For USD, this
    means rounding to the nearest dollar).
    """

    rounding_method: Required[Literal["HALF_UP", "FLOOR", "CEILING"]]


class PackageCustomizationsAddRecurringCommitProrationRoundingInvoice(TypedDict, total=False):
    decimal_places: Required[float]
    """Number of decimal places to round to.

    Applied directly to the stored monetary representation. Negative values round to
    powers of 10 (e.g., -2 rounds to nearest 100 in the stored unit. For USD, this
    means rounding to the nearest dollar).
    """

    rounding_method: Required[Literal["HALF_UP", "FLOOR", "CEILING"]]


class PackageCustomizationsAddRecurringCommitProrationRounding(TypedDict, total=False):
    """Optional rounding configuration for prorated recurring commit amounts."""

    access: PackageCustomizationsAddRecurringCommitProrationRoundingAccess

    invoice: PackageCustomizationsAddRecurringCommitProrationRoundingInvoice


class PackageCustomizationsAddRecurringCommitSubscriptionConfigApplySeatIncreaseConfig(TypedDict, total=False):
    is_prorated: Required[bool]
    """Indicates whether a mid-period seat increase should be prorated."""


class PackageCustomizationsAddRecurringCommitSubscriptionConfig(TypedDict, total=False):
    """
    Attach a subscription to the recurring commit/credit: a subscription added in the same customization (by its temporary_id) or a subscription defined on the package.
    """

    apply_seat_increase_config: Required[
        PackageCustomizationsAddRecurringCommitSubscriptionConfigApplySeatIncreaseConfig
    ]

    access_policy: Literal["BILLING_PERIOD_PAID", "INITIAL_BILLING_PERIOD_PAID_ONLY"]
    """
    Controls when a customer can access recurring commit or credit child balances
    when the attached subscription is payment-gated. `BILLING_PERIOD_PAID` releases
    each balance after payment for its billing period.
    `INITIAL_BILLING_PERIOD_PAID_ONLY` releases all balances after the first
    payment.
    """

    allocation: Literal["INDIVIDUAL", "POOLED"]
    """If set to POOLED, allocation added per seat is pooled across the account.

    If set to INDIVIDUAL, each seat in the subscription will have its own
    allocation.
    """

    subscription_id: str
    """
    The temporary_id of a subscription added in the same customization
    (add_subscriptions).
    """

    template_subscription_alias: str
    """
    Human-readable alias of a subscription template on the package, as an
    alternative to template_subscription_id.
    """

    template_subscription_id: str
    """ID of a subscription template on the package.

    The recurring commit/credit is attached to the subscription the contract creates
    from it.
    """


class PackageCustomizationsAddRecurringCommit(TypedDict, total=False):
    access_amount: Required[PackageCustomizationsAddRecurringCommitAccessAmount]
    """The amount of commit to grant."""

    commit_duration: Required[PackageCustomizationsAddRecurringCommitCommitDuration]
    """Defines the length of the access schedule for each created commit/credit.

    The value represents the number of units. Unit defaults to "PERIODS", where the
    length of a period is determined by the recurrence_frequency.
    """

    priority: Required[float]
    """Will be passed down to the individual commits"""

    product_id: Required[str]

    starting_at: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """determines the start time for the first commit"""

    anchor_date: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """The date this recurring commit's or credit's periods are anchored to.

    Must be on or before `starting_at`. If omitted, periods are anchored to
    `starting_at` when `recurrence_frequency` is set, and to the contract's usage
    statement billing anchor otherwise.
    """

    applicable_product_ids: SequenceNotStr[str]
    """Will be passed down to the individual commits"""

    applicable_product_tags: SequenceNotStr[str]
    """Will be passed down to the individual commits"""

    custom_fields: Dict[str, str]
    """Custom fields to be added eg. { "key1": "value1", "key2": "value2" }"""

    description: str
    """Will be passed down to the individual commits"""

    ending_before: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """Determines when the contract will stop creating recurring commits. optional"""

    hierarchy_configuration: CommitHierarchyConfiguration
    """Optional configuration for recurring commit/credit hierarchy access control"""

    invoice_amount: PackageCustomizationsAddRecurringCommitInvoiceAmount
    """The amount the customer should be billed for the commit. Not required."""

    name: str
    """displayed on invoices. will be passed through to the individual commits"""

    netsuite_sales_order_id: str
    """Will be passed down to the individual commits"""

    proration: Literal["NONE", "FIRST", "LAST", "FIRST_AND_LAST"]
    """Determines whether the first and last commit will be prorated.

    If not provided, the default is FIRST_AND_LAST (i.e. prorate both the first and
    last commits).
    """

    proration_rounding: PackageCustomizationsAddRecurringCommitProrationRounding
    """Optional rounding configuration for prorated recurring commit amounts."""

    rate_type: Literal["COMMIT_RATE", "LIST_RATE"]
    """Whether the created commits will use the commit rate or list rate"""

    recurrence_frequency: Literal["MONTHLY", "QUARTERLY", "SEMI_ANNUAL", "ANNUAL", "WEEKLY", "DAILY"]
    """The frequency at which the recurring commits will be created.

    If not provided: - The commits will be created on the usage invoice frequency.
    If provided: - The period defined in the duration will correspond to this
    frequency. - Commits will be created aligned with the recurring commit's
    starting_at rather than the usage invoice dates. - Daily recurring commits have
    a limit of one per contract, and are unable to be created with seat-based
    subscriptions
    """

    rollover_fraction: float
    """Will be passed down to the individual commits.

    This controls how much of an individual unexpired commit will roll over upon
    contract transition. Must be between 0 and 1.
    """

    specifiers: Iterable[CommitSpecifierInput]
    """
    List of filters that determine what kind of customer usage draws down a commit
    or credit. A customer's usage needs to meet the condition of at least one of the
    specifiers to contribute to a commit's or credit's drawdown. This field cannot
    be used together with `applicable_product_ids` or `applicable_product_tags`.
    """

    subscription_config: PackageCustomizationsAddRecurringCommitSubscriptionConfig
    """
    Attach a subscription to the recurring commit/credit: a subscription added in
    the same customization (by its temporary_id) or a subscription defined on the
    package.
    """

    temporary_id: str
    """
    A temporary ID that can be used to reference the recurring commit for commit
    specific overrides.
    """


class PackageCustomizationsAddRecurringCreditAccessAmount(TypedDict, total=False):
    """The amount of commit to grant."""

    unit_price: Required[float]

    access_type: Literal["SPEND", "QUANTITY"]
    """Indicates how the balance of child commits is drawn down.

    `SPEND` deducts the dollar cost of usage. `QUANTITY` deducts the number of units
    used.
    """

    credit_type_id: str
    """Defaults to USD (cents) if not passed"""

    quantity: float
    """
    This field is required unless a subscription is attached via
    `subscription_config`.
    """


class PackageCustomizationsAddRecurringCreditCommitDuration(TypedDict, total=False):
    """Defines the length of the access schedule for each created commit/credit.

    The value represents the number of units. Unit defaults to "PERIODS", where the length of a period is determined by the recurrence_frequency.
    """

    value: Required[float]

    unit: Literal["PERIODS"]


class PackageCustomizationsAddRecurringCreditProrationRoundingAccess(TypedDict, total=False):
    decimal_places: Required[float]
    """Number of decimal places to round to.

    Applied directly to the stored monetary representation. Negative values round to
    powers of 10 (e.g., -2 rounds to nearest 100 in the stored unit. For USD, this
    means rounding to the nearest dollar).
    """

    rounding_method: Required[Literal["HALF_UP", "FLOOR", "CEILING"]]


class PackageCustomizationsAddRecurringCreditProrationRounding(TypedDict, total=False):
    """Optional rounding configuration for prorated recurring credit amounts."""

    access: PackageCustomizationsAddRecurringCreditProrationRoundingAccess


class PackageCustomizationsAddRecurringCreditSubscriptionConfigApplySeatIncreaseConfig(TypedDict, total=False):
    is_prorated: Required[bool]
    """Indicates whether a mid-period seat increase should be prorated."""


class PackageCustomizationsAddRecurringCreditSubscriptionConfig(TypedDict, total=False):
    """
    Attach a subscription to the recurring commit/credit: a subscription added in the same customization (by its temporary_id) or a subscription defined on the package.
    """

    apply_seat_increase_config: Required[
        PackageCustomizationsAddRecurringCreditSubscriptionConfigApplySeatIncreaseConfig
    ]

    access_policy: Literal["BILLING_PERIOD_PAID", "INITIAL_BILLING_PERIOD_PAID_ONLY"]
    """
    Controls when a customer can access recurring commit or credit child balances
    when the attached subscription is payment-gated. `BILLING_PERIOD_PAID` releases
    each balance after payment for its billing period.
    `INITIAL_BILLING_PERIOD_PAID_ONLY` releases all balances after the first
    payment.
    """

    allocation: Literal["INDIVIDUAL", "POOLED"]
    """If set to POOLED, allocation added per seat is pooled across the account.

    If set to INDIVIDUAL, each seat in the subscription will have its own
    allocation.
    """

    subscription_id: str
    """
    The temporary_id of a subscription added in the same customization
    (add_subscriptions).
    """

    template_subscription_alias: str
    """
    Human-readable alias of a subscription template on the package, as an
    alternative to template_subscription_id.
    """

    template_subscription_id: str
    """ID of a subscription template on the package.

    The recurring commit/credit is attached to the subscription the contract creates
    from it.
    """


class PackageCustomizationsAddRecurringCredit(TypedDict, total=False):
    access_amount: Required[PackageCustomizationsAddRecurringCreditAccessAmount]
    """The amount of commit to grant."""

    commit_duration: Required[PackageCustomizationsAddRecurringCreditCommitDuration]
    """Defines the length of the access schedule for each created commit/credit.

    The value represents the number of units. Unit defaults to "PERIODS", where the
    length of a period is determined by the recurrence_frequency.
    """

    priority: Required[float]
    """Will be passed down to the individual commits"""

    product_id: Required[str]

    starting_at: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """determines the start time for the first commit"""

    anchor_date: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """The date this recurring commit's or credit's periods are anchored to.

    Must be on or before `starting_at`. If omitted, periods are anchored to
    `starting_at` when `recurrence_frequency` is set, and to the contract's usage
    statement billing anchor otherwise.
    """

    applicable_product_ids: SequenceNotStr[str]
    """Will be passed down to the individual commits"""

    applicable_product_tags: SequenceNotStr[str]
    """Will be passed down to the individual commits"""

    custom_fields: Dict[str, str]
    """Custom fields to be added eg. { "key1": "value1", "key2": "value2" }"""

    description: str
    """Will be passed down to the individual commits"""

    ending_before: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """Determines when the contract will stop creating recurring commits. optional"""

    hierarchy_configuration: CommitHierarchyConfiguration
    """Optional configuration for recurring commit/credit hierarchy access control"""

    name: str
    """displayed on invoices. will be passed through to the individual commits"""

    netsuite_sales_order_id: str
    """Will be passed down to the individual commits"""

    proration: Literal["NONE", "FIRST", "LAST", "FIRST_AND_LAST"]
    """Determines whether the first and last commit will be prorated.

    If not provided, the default is FIRST_AND_LAST (i.e. prorate both the first and
    last commits).
    """

    proration_rounding: PackageCustomizationsAddRecurringCreditProrationRounding
    """Optional rounding configuration for prorated recurring credit amounts."""

    rate_type: Literal["COMMIT_RATE", "LIST_RATE"]
    """Whether the created commits will use the commit rate or list rate"""

    recurrence_frequency: Literal["MONTHLY", "QUARTERLY", "SEMI_ANNUAL", "ANNUAL", "WEEKLY", "DAILY"]
    """The frequency at which the recurring commits will be created.

    If not provided: - The commits will be created on the usage invoice frequency.
    If provided: - The period defined in the duration will correspond to this
    frequency. - Commits will be created aligned with the recurring commit's
    starting_at rather than the usage invoice dates. - Daily recurring commits have
    a limit of one per contract, and are unable to be created with seat-based
    subscriptions
    """

    rollover_fraction: float
    """Will be passed down to the individual commits.

    This controls how much of an individual unexpired commit will roll over upon
    contract transition. Must be between 0 and 1.
    """

    specifiers: Iterable[CommitSpecifierInput]
    """
    List of filters that determine what kind of customer usage draws down a commit
    or credit. A customer's usage needs to meet the condition of at least one of the
    specifiers to contribute to a commit's or credit's drawdown. This field cannot
    be used together with `applicable_product_ids` or `applicable_product_tags`.
    """

    subscription_config: PackageCustomizationsAddRecurringCreditSubscriptionConfig
    """
    Attach a subscription to the recurring commit/credit: a subscription added in
    the same customization (by its temporary_id) or a subscription defined on the
    package.
    """

    temporary_id: str
    """
    A temporary ID that can be used to reference the recurring commit for commit
    specific overrides.
    """


class PackageCustomizationsAddScheduledChargeScheduleRecurringSchedule(TypedDict, total=False):
    """Enter the unit price and quantity for the charge or instead only send the amount.

    If amount is sent, the unit price is assumed to be the amount and quantity is inferred to be 1.
    """

    amount_distribution: Required[Literal["DIVIDED", "DIVIDED_ROUNDED", "EACH"]]

    ending_before: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """RFC 3339 timestamp (exclusive)."""

    frequency: Required[Literal["MONTHLY", "QUARTERLY", "SEMI_ANNUAL", "ANNUAL"]]

    starting_at: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """RFC 3339 timestamp (inclusive)."""

    amount: float
    """Amount for the charge.

    Can be provided instead of unit_price and quantity. If amount is sent, the
    unit_price is assumed to be the amount and quantity is inferred to be 1.
    """

    quantity: float
    """Quantity for the charge.

    Will be multiplied by unit_price to determine the amount and must be specified
    with unit_price. If specified amount cannot be provided.
    """

    unit_price: float
    """Unit price for the charge.

    Will be multiplied by quantity to determine the amount and must be specified
    with quantity. If specified amount cannot be provided.
    """


class PackageCustomizationsAddScheduledChargeScheduleScheduleItem(TypedDict, total=False):
    timestamp: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """timestamp of the scheduled event"""

    amount: float
    """Amount for the charge.

    Can be provided instead of unit_price and quantity. If amount is sent, the
    unit_price is assumed to be the amount and quantity is inferred to be 1.
    """

    quantity: float
    """Quantity for the charge.

    Will be multiplied by unit_price to determine the amount and must be specified
    with unit_price. If specified amount cannot be provided.
    """

    unit_price: float
    """Unit price for the charge.

    Will be multiplied by quantity to determine the amount and must be specified
    with quantity. If specified amount cannot be provided.
    """


class PackageCustomizationsAddScheduledChargeSchedule(TypedDict, total=False):
    """Must provide either schedule_items or recurring_schedule."""

    credit_type_id: str
    """Defaults to USD (cents) if not passed."""

    do_not_invoice: bool
    """This field is only applicable to commit invoice schedules.

    If true, this schedule will not generate an invoice.
    """

    quantity_to_fiat_conversion_rate: float
    """Positive conversion rate from unused quantity units to the invoice currency.

    Must be greater than zero; zero-rate postpaid settlement is not supported.
    Required when adding quantity postpaid commits. Specify invoice amount or both
    unit_price and quantity; the invoice total must equal access quantity times this
    rate.
    """

    recurring_schedule: PackageCustomizationsAddScheduledChargeScheduleRecurringSchedule
    """Enter the unit price and quantity for the charge or instead only send the
    amount.

    If amount is sent, the unit price is assumed to be the amount and quantity is
    inferred to be 1.
    """

    schedule_items: Iterable[PackageCustomizationsAddScheduledChargeScheduleScheduleItem]
    """Either provide amount or provide both unit_price and quantity."""


class PackageCustomizationsAddScheduledCharge(TypedDict, total=False):
    product_id: Required[str]

    schedule: Required[PackageCustomizationsAddScheduledChargeSchedule]
    """Must provide either schedule_items or recurring_schedule."""

    custom_fields: Dict[str, str]
    """Custom fields to be added eg. { "key1": "value1", "key2": "value2" }"""

    name: str
    """displayed on invoices"""

    netsuite_sales_order_id: str
    """This field's availability is dependent on your client's configuration."""


class PackageCustomizationsAddSpendTrackerApplicableSpendSpecifier(TypedDict, total=False):
    sources: Required[List[Literal["THRESHOLD_RECHARGE", "MANUAL"]]]

    spend_type: Required[Literal["COMMIT_PURCHASE"]]

    discounted: Literal["ANY", "DISCOUNTED_ONLY", "UNDISCOUNTED_ONLY"]
    """Filter by whether the spend was discounted. Defaults to ANY if omitted."""


class PackageCustomizationsAddSpendTracker(TypedDict, total=False):
    alias: Required[str]
    """Human-readable identifier, unique per contract."""

    applicable_spend_specifiers: Required[Iterable[PackageCustomizationsAddSpendTrackerApplicableSpendSpecifier]]

    credit_type_id: Required[str]

    reset_frequency: Required[Literal["BILLING_PERIOD"]]


class PackageCustomizationsAddSubscriptionProrationRounding(TypedDict, total=False):
    decimal_places: Required[float]
    """Number of decimal places to round to.

    Applied directly to the stored monetary representation. Negative values round to
    powers of 10 (e.g., -2 rounds to nearest 100 in the stored unit. For USD, this
    means rounding to the nearest dollar).
    """

    rounding_method: Required[Literal["HALF_UP", "FLOOR", "CEILING"]]


class PackageCustomizationsAddSubscriptionProration(TypedDict, total=False):
    invoice_behavior: Literal["BILL_IMMEDIATELY", "BILL_ON_NEXT_COLLECTION_DATE"]
    """
    Indicates how mid-period quantity adjustments are invoiced.
    **BILL_IMMEDIATELY**: Only available when collection schedule is `ADVANCE`. The
    quantity increase will be billed immediately on the scheduled date.
    **BILL_ON_NEXT_COLLECTION_DATE**: The quantity increase will be billed for
    in-arrears at the end of the period.
    """

    is_prorated: bool
    """Indicates if the partial period will be prorated or charged a full amount."""

    rounding: PackageCustomizationsAddSubscriptionProrationRounding


class PackageCustomizationsAddSubscriptionSubscriptionRate(TypedDict, total=False):
    billing_frequency: Required[Literal["MONTHLY", "QUARTERLY", "SEMI_ANNUAL", "ANNUAL", "WEEKLY"]]
    """Frequency to bill subscription with.

    Together with product_id, must match existing rate on the rate card.
    """

    product_id: Required[str]
    """Must be subscription type product"""


class PackageCustomizationsAddSubscriptionBillingCycleConfig(TypedDict, total=False):
    anchor_date: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """The date to anchor the billing cycle to.

    If omitted, defaults to the contract's usage invoice billing cycle anchor date.
    """

    invoice_placement: Literal["ON_SCHEDULED_INVOICE", "ON_USAGE_INVOICE"]
    """
    Controls whether this subscription consolidates onto usage invoices or gets its
    own scheduled invoice. Defaults to ON_USAGE_INVOICE if omitted.
    """


class PackageCustomizationsAddSubscriptionPaymentGateConfig(TypedDict, total=False):
    payment_gate_type: Required[Literal["STRIPE"]]
    """Gate access to the subscription based on successful collection of payment.

    Select STRIPE for Metronome to facilitate payment via Stripe.
    """

    tax_type: Literal["NONE", "STRIPE"]
    """Stripe tax is only supported for Stripe payment gateway.

    Select NONE if you do not wish Metronome to calculate tax on your behalf.
    Leaving this field blank will default to NONE.
    """


class PackageCustomizationsAddSubscriptionSeatConfig(TypedDict, total=False):
    initial_seat_ids: Required[SequenceNotStr[str]]
    """The initial assigned seats on this subscription."""

    seat_group_key: Required[str]
    """
    The property name, sent on usage events, that identifies the seat ID associated
    with the usage event. For example, the property name might be seat_id or
    user_id. The property must be set as a group key on billable metrics and a
    presentation/pricing group key on contract products. This allows linked
    recurring credits with an allocation per seat to be consumed by only one seat's
    usage.
    """

    initial_unassigned_seats: float
    """The initial amount of unassigned seats on this subscription."""


class PackageCustomizationsAddSubscription(TypedDict, total=False):
    collection_schedule: Required[Literal["ADVANCE", "ARREARS"]]

    proration: Required[PackageCustomizationsAddSubscriptionProration]

    subscription_rate: Required[PackageCustomizationsAddSubscriptionSubscriptionRate]

    billing_cycle_config: PackageCustomizationsAddSubscriptionBillingCycleConfig

    custom_fields: Dict[str, str]
    """Custom fields to be added eg. { "key1": "value1", "key2": "value2" }"""

    description: str

    ending_before: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """Exclusive end time for the subscription.

    If not provided, subscription inherits contract end date.
    """

    initial_quantity: float
    """The initial quantity for the subscription.

    It must be non-negative value. Required if quantity_management_mode is
    QUANTITY_ONLY.
    """

    name: str

    payment_gate_config: PackageCustomizationsAddSubscriptionPaymentGateConfig

    quantity_management_mode: Literal["SEAT_BASED", "QUANTITY_ONLY"]
    """Determines how the subscription's quantity is controlled.

    Defaults to QUANTITY_ONLY. **QUANTITY_ONLY**: The subscription quantity is
    specified directly on the subscription. `initial_quantity` must be provided with
    this option. Compatible with recurring commits/credits that use POOLED
    allocation. **SEAT_BASED**: Use when you want to pass specific seat identifiers
    (e.g. add user_123) to increment and decrement a subscription quantity, rather
    than directly providing the quantity. You must use a **SEAT_BASED** subscription
    to use a linked recurring credit with an allocation per seat. `seat_config` must
    be provided with this option.
    """

    seat_config: PackageCustomizationsAddSubscriptionSeatConfig

    starting_at: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """Inclusive start time for the subscription.

    If not provided, defaults to contract start date
    """

    temporary_id: str
    """
    A temporary ID used to reference the subscription in recurring commit/credit
    subscription configs created within the same payload.
    """


class PackageCustomizationsModifyRecurringCommit(TypedDict, total=False):
    anchor_date: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """
    Recurring cycle anchor date for this recurring commit or credit, required when
    the template's `anchor_date` is `CUSTOM_DATE` and disallowed otherwise. Must be
    on or before the recurring commit's or credit's `starting_at`.
    """

    template_recurring_commit_id: Required[str]
    """ID of the template recurring commit on the package to customize."""


class PackageCustomizationsModifyRecurringCredit(TypedDict, total=False):
    anchor_date: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """
    Recurring cycle anchor date for this recurring commit or credit, required when
    the template's `anchor_date` is `CUSTOM_DATE` and disallowed otherwise. Must be
    on or before the recurring commit's or credit's `starting_at`.
    """

    template_recurring_credit_id: Required[str]
    """ID of the template recurring credit on the package to customize."""


class PackageCustomizationsModifySubscription(TypedDict, total=False):
    initial_quantity: float
    """The initial quantity for the subscription.

    Must be a non-negative value. Provide for a QUANTITY_ONLY subscription.
    """

    initial_seat_ids: SequenceNotStr[str]
    """Seat identifiers to assign at the start of a SEAT_BASED subscription."""

    initial_unassigned_seats: float
    """
    Number of unassigned seats to provision at the start of a SEAT_BASED
    subscription.
    """

    subscription_anchor_date: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """
    Billing cycle anchor date for this subscription, required when the template's
    billing_cycle_anchor is CUSTOM_DATE and disallowed otherwise. Must be on or
    before the subscription's starting_at.
    """

    template_subscription_alias: str
    """
    Human-readable alias of the template subscription on the package to customize,
    as an alternative to template_subscription_id. Provide exactly one of the two.
    """

    template_subscription_id: str
    """ID of the template subscription on the package to customize.

    Provide exactly one of template_subscription_id or template_subscription_alias.
    """


class PackageCustomizationsModifyUsageStatementSchedule(TypedDict, total=False):
    """
    Per-contract adjustments to the usage statement schedule defined on the package.
    """

    billing_anchor_date: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """
    Billing cycle anchor date, required when the package's usage statement schedule
    uses a CUSTOM_DATE anchor and disallowed otherwise. Must be on or before the
    contract's starting_at.
    """


class PackageCustomizationsSetBillingProviderConfiguration(TypedDict, total=False):
    """
    Billing provider configuration for the contract, replacing the package's billing provider. Provide either an ID or the provider and delivery method, as for create_contract's billing_provider_configuration. Set billing_provider_configuration_id to null to create the contract with no billing provider.
    """

    billing_provider: Literal["aws_marketplace", "azure_marketplace", "gcp_marketplace", "stripe", "netsuite"]
    """Do not specify if using billing_provider_configuration_id."""

    billing_provider_configuration_id: Optional[str]
    """The Metronome ID of the billing provider configuration.

    Use when a customer has multiple configurations with the same billing provider
    and delivery method. Otherwise, specify the billing_provider and
    delivery_method. Null creates the contract with no billing provider.
    """

    delivery_method: Literal["direct_to_billing_provider", "aws_sqs", "aws_sns"]
    """Do not specify if using billing_provider_configuration_id."""


class PackageCustomizations(TypedDict, total=False):
    """
    Adjustments applied on top of the package's baseline configuration when provisioning the contract.
    """

    add_commits: Iterable[PackageCustomizationsAddCommit]
    """Commits added to the contract on top of the package's baseline configuration.

    Same shape as create_contract's commits.
    """

    add_credits: Iterable[PackageCustomizationsAddCredit]
    """Credits added to the contract on top of the package's baseline configuration.

    Same shape as create_contract's credits.
    """

    add_overrides: Iterable[PackageCustomizationsAddOverride]
    """
    Rate overrides layered onto the contract on top of the package's baseline
    configuration. Same shape as create_contract's overrides, except override
    specifiers can also name commits defined on the package by template id.
    """

    add_recurring_commits: Iterable[PackageCustomizationsAddRecurringCommit]
    """
    Recurring commits added to the contract on top of the package's baseline
    configuration. Same shape as create_contract's recurring_commits, except
    subscription_config can also name a subscription defined on the package by
    template_subscription_id or template_subscription_alias.
    """

    add_recurring_credits: Iterable[PackageCustomizationsAddRecurringCredit]
    """
    Recurring credits added to the contract on top of the package's baseline
    configuration. Same shape as create_contract's recurring_credits, except
    subscription_config can also name a subscription defined on the package by
    template_subscription_id or template_subscription_alias.
    """

    add_scheduled_charges: Iterable[PackageCustomizationsAddScheduledCharge]
    """
    Scheduled charges added to the contract on top of the package's baseline
    configuration. Same shape as create_contract's scheduled_charges.
    """

    add_spend_trackers: Iterable[PackageCustomizationsAddSpendTracker]
    """
    Spend trackers added to the contract on top of the package's baseline
    configuration. Same shape as create_contract's spend_trackers; aliases must be
    unique within a contract.
    """

    add_subscriptions: Iterable[PackageCustomizationsAddSubscription]
    """
    New subscriptions added to the contract on top of the package's baseline
    configuration. Distinct from modify_subscriptions, which adjusts subscriptions
    defined on the package template. Same shape as create_contract's subscriptions.
    """

    modify_recurring_commits: Iterable[PackageCustomizationsModifyRecurringCommit]
    """Per-contract values for recurring commits defined on the package.

    Every template recurring commit whose `anchor_date` is `CUSTOM_DATE` needs
    exactly one entry.
    """

    modify_recurring_credits: Iterable[PackageCustomizationsModifyRecurringCredit]
    """Per-contract values for recurring credits defined on the package.

    Every template recurring credit whose `anchor_date` is `CUSTOM_DATE` needs
    exactly one entry.
    """

    modify_subscriptions: Iterable[PackageCustomizationsModifySubscription]
    """Per-subscription overrides for the subscriptions defined on the package
    template.

    Each entry targets one template subscription and sets its starting quantity or
    seats.
    """

    modify_usage_statement_schedule: PackageCustomizationsModifyUsageStatementSchedule
    """
    Per-contract adjustments to the usage statement schedule defined on the package.
    """

    set_billing_provider_configuration: PackageCustomizationsSetBillingProviderConfiguration
    """
    Billing provider configuration for the contract, replacing the package's billing
    provider. Provide either an ID or the provider and delivery method, as for
    create_contract's billing_provider_configuration. Set
    billing_provider_configuration_id to null to create the contract with no billing
    provider.
    """

    set_prepaid_balance_threshold_configuration: PrepaidBalanceThresholdConfiguration
    """
    Prepaid balance (credit balance recharge) threshold configuration for the
    contract, using set (create-or-replace) semantics: supply the complete
    configuration and it replaces the package's baseline in full. Same shape as
    create_contract's prepaid_balance_threshold_configuration.
    """

    set_spend_threshold_configuration: SpendThresholdConfiguration
    """
    Spend threshold configuration for the contract, using set (create-or-replace)
    semantics: supply the complete configuration and it replaces the package's
    baseline in full. Same shape as create_contract's spend_threshold_configuration.
    """


class ProfessionalService(TypedDict, total=False):
    max_amount: Required[float]
    """Maximum amount for the term."""

    product_id: Required[str]

    quantity: Required[float]
    """Quantity for the charge.

    Will be multiplied by unit_price to determine the amount.
    """

    unit_price: Required[float]
    """Unit price for the charge.

    Will be multiplied by quantity to determine the amount and must be specified.
    """

    custom_fields: Dict[str, str]
    """Custom fields to be added eg. { "key1": "value1", "key2": "value2" }"""

    description: str

    netsuite_sales_order_id: str
    """This field's availability is dependent on your client's configuration."""


class RecurringCommitAccessAmount(TypedDict, total=False):
    """The amount of commit to grant."""

    unit_price: Required[float]

    access_type: Literal["SPEND", "QUANTITY"]
    """Indicates how the balance of child commits is drawn down.

    `SPEND` deducts the dollar cost of usage. `QUANTITY` deducts the number of units
    used.
    """

    credit_type_id: str
    """Defaults to USD (cents) if not passed"""

    quantity: float
    """
    This field is required unless a subscription is attached via
    `subscription_config`.
    """


class RecurringCommitCommitDuration(TypedDict, total=False):
    """Defines the length of the access schedule for each created commit/credit.

    The value represents the number of units. Unit defaults to "PERIODS", where the length of a period is determined by the recurrence_frequency.
    """

    value: Required[float]

    unit: Literal["PERIODS"]


class RecurringCommitInvoiceAmount(TypedDict, total=False):
    """The amount the customer should be billed for the commit. Not required."""

    credit_type_id: Required[str]

    quantity: Required[float]

    unit_price: Required[float]


class RecurringCommitProrationRoundingAccess(TypedDict, total=False):
    decimal_places: Required[float]
    """Number of decimal places to round to.

    Applied directly to the stored monetary representation. Negative values round to
    powers of 10 (e.g., -2 rounds to nearest 100 in the stored unit. For USD, this
    means rounding to the nearest dollar).
    """

    rounding_method: Required[Literal["HALF_UP", "FLOOR", "CEILING"]]


class RecurringCommitProrationRoundingInvoice(TypedDict, total=False):
    decimal_places: Required[float]
    """Number of decimal places to round to.

    Applied directly to the stored monetary representation. Negative values round to
    powers of 10 (e.g., -2 rounds to nearest 100 in the stored unit. For USD, this
    means rounding to the nearest dollar).
    """

    rounding_method: Required[Literal["HALF_UP", "FLOOR", "CEILING"]]


class RecurringCommitProrationRounding(TypedDict, total=False):
    """Optional rounding configuration for prorated recurring commit amounts."""

    access: RecurringCommitProrationRoundingAccess

    invoice: RecurringCommitProrationRoundingInvoice


class RecurringCommitSubscriptionConfigApplySeatIncreaseConfig(TypedDict, total=False):
    is_prorated: Required[bool]
    """Indicates whether a mid-period seat increase should be prorated."""


class RecurringCommitSubscriptionConfig(TypedDict, total=False):
    """Attach a subscription to the recurring commit/credit."""

    apply_seat_increase_config: Required[RecurringCommitSubscriptionConfigApplySeatIncreaseConfig]

    subscription_id: Required[str]
    """ID of the subscription to configure on the recurring commit/credit."""

    access_policy: Literal["BILLING_PERIOD_PAID", "INITIAL_BILLING_PERIOD_PAID_ONLY"]
    """
    Controls when a customer can access recurring commit or credit child balances
    when the attached subscription is payment-gated. `BILLING_PERIOD_PAID` releases
    each balance after payment for its billing period.
    `INITIAL_BILLING_PERIOD_PAID_ONLY` releases all balances after the first
    payment.
    """

    allocation: Literal["INDIVIDUAL", "POOLED"]
    """If set to POOLED, allocation added per seat is pooled across the account.

    If set to INDIVIDUAL, each seat in the subscription will have its own
    allocation.
    """


class RecurringCommit(TypedDict, total=False):
    access_amount: Required[RecurringCommitAccessAmount]
    """The amount of commit to grant."""

    commit_duration: Required[RecurringCommitCommitDuration]
    """Defines the length of the access schedule for each created commit/credit.

    The value represents the number of units. Unit defaults to "PERIODS", where the
    length of a period is determined by the recurrence_frequency.
    """

    priority: Required[float]
    """Will be passed down to the individual commits"""

    product_id: Required[str]

    starting_at: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """determines the start time for the first commit"""

    anchor_date: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """The date this recurring commit's or credit's periods are anchored to.

    Must be on or before `starting_at`. If omitted, periods are anchored to
    `starting_at` when `recurrence_frequency` is set, and to the contract's usage
    statement billing anchor otherwise.
    """

    applicable_product_ids: SequenceNotStr[str]
    """Will be passed down to the individual commits"""

    applicable_product_tags: SequenceNotStr[str]
    """Will be passed down to the individual commits"""

    custom_fields: Dict[str, str]
    """Custom fields to be added eg. { "key1": "value1", "key2": "value2" }"""

    description: str
    """Will be passed down to the individual commits"""

    ending_before: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """Determines when the contract will stop creating recurring commits. optional"""

    hierarchy_configuration: CommitHierarchyConfiguration
    """Optional configuration for recurring commit/credit hierarchy access control"""

    invoice_amount: RecurringCommitInvoiceAmount
    """The amount the customer should be billed for the commit. Not required."""

    name: str
    """displayed on invoices. will be passed through to the individual commits"""

    netsuite_sales_order_id: str
    """Will be passed down to the individual commits"""

    proration: Literal["NONE", "FIRST", "LAST", "FIRST_AND_LAST"]
    """Determines whether the first and last commit will be prorated.

    If not provided, the default is FIRST_AND_LAST (i.e. prorate both the first and
    last commits).
    """

    proration_rounding: RecurringCommitProrationRounding
    """Optional rounding configuration for prorated recurring commit amounts."""

    rate_type: Literal["COMMIT_RATE", "LIST_RATE"]
    """Whether the created commits will use the commit rate or list rate"""

    recurrence_frequency: Literal["MONTHLY", "QUARTERLY", "SEMI_ANNUAL", "ANNUAL", "WEEKLY", "DAILY"]
    """The frequency at which the recurring commits will be created.

    If not provided: - The commits will be created on the usage invoice frequency.
    If provided: - The period defined in the duration will correspond to this
    frequency. - Commits will be created aligned with the recurring commit's
    starting_at rather than the usage invoice dates. - Daily recurring commits have
    a limit of one per contract, and are unable to be created with seat-based
    subscriptions
    """

    rollover_fraction: float
    """Will be passed down to the individual commits.

    This controls how much of an individual unexpired commit will roll over upon
    contract transition. Must be between 0 and 1.
    """

    specifiers: Iterable[CommitSpecifierInput]
    """
    List of filters that determine what kind of customer usage draws down a commit
    or credit. A customer's usage needs to meet the condition of at least one of the
    specifiers to contribute to a commit's or credit's drawdown. This field cannot
    be used together with `applicable_product_ids` or `applicable_product_tags`.
    """

    subscription_config: RecurringCommitSubscriptionConfig
    """Attach a subscription to the recurring commit/credit."""

    temporary_id: str
    """
    A temporary ID that can be used to reference the recurring commit for commit
    specific overrides.
    """


class RecurringCreditAccessAmount(TypedDict, total=False):
    """The amount of commit to grant."""

    unit_price: Required[float]

    access_type: Literal["SPEND", "QUANTITY"]
    """Indicates how the balance of child commits is drawn down.

    `SPEND` deducts the dollar cost of usage. `QUANTITY` deducts the number of units
    used.
    """

    credit_type_id: str
    """Defaults to USD (cents) if not passed"""

    quantity: float
    """
    This field is required unless a subscription is attached via
    `subscription_config`.
    """


class RecurringCreditCommitDuration(TypedDict, total=False):
    """Defines the length of the access schedule for each created commit/credit.

    The value represents the number of units. Unit defaults to "PERIODS", where the length of a period is determined by the recurrence_frequency.
    """

    value: Required[float]

    unit: Literal["PERIODS"]


class RecurringCreditProrationRoundingAccess(TypedDict, total=False):
    decimal_places: Required[float]
    """Number of decimal places to round to.

    Applied directly to the stored monetary representation. Negative values round to
    powers of 10 (e.g., -2 rounds to nearest 100 in the stored unit. For USD, this
    means rounding to the nearest dollar).
    """

    rounding_method: Required[Literal["HALF_UP", "FLOOR", "CEILING"]]


class RecurringCreditProrationRounding(TypedDict, total=False):
    """Optional rounding configuration for prorated recurring credit amounts."""

    access: RecurringCreditProrationRoundingAccess


class RecurringCreditSubscriptionConfigApplySeatIncreaseConfig(TypedDict, total=False):
    is_prorated: Required[bool]
    """Indicates whether a mid-period seat increase should be prorated."""


class RecurringCreditSubscriptionConfig(TypedDict, total=False):
    """Attach a subscription to the recurring commit/credit."""

    apply_seat_increase_config: Required[RecurringCreditSubscriptionConfigApplySeatIncreaseConfig]

    subscription_id: Required[str]
    """ID of the subscription to configure on the recurring commit/credit."""

    access_policy: Literal["BILLING_PERIOD_PAID", "INITIAL_BILLING_PERIOD_PAID_ONLY"]
    """
    Controls when a customer can access recurring commit or credit child balances
    when the attached subscription is payment-gated. `BILLING_PERIOD_PAID` releases
    each balance after payment for its billing period.
    `INITIAL_BILLING_PERIOD_PAID_ONLY` releases all balances after the first
    payment.
    """

    allocation: Literal["INDIVIDUAL", "POOLED"]
    """If set to POOLED, allocation added per seat is pooled across the account.

    If set to INDIVIDUAL, each seat in the subscription will have its own
    allocation.
    """


class RecurringCredit(TypedDict, total=False):
    access_amount: Required[RecurringCreditAccessAmount]
    """The amount of commit to grant."""

    commit_duration: Required[RecurringCreditCommitDuration]
    """Defines the length of the access schedule for each created commit/credit.

    The value represents the number of units. Unit defaults to "PERIODS", where the
    length of a period is determined by the recurrence_frequency.
    """

    priority: Required[float]
    """Will be passed down to the individual commits"""

    product_id: Required[str]

    starting_at: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """determines the start time for the first commit"""

    anchor_date: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """The date this recurring commit's or credit's periods are anchored to.

    Must be on or before `starting_at`. If omitted, periods are anchored to
    `starting_at` when `recurrence_frequency` is set, and to the contract's usage
    statement billing anchor otherwise.
    """

    applicable_product_ids: SequenceNotStr[str]
    """Will be passed down to the individual commits"""

    applicable_product_tags: SequenceNotStr[str]
    """Will be passed down to the individual commits"""

    custom_fields: Dict[str, str]
    """Custom fields to be added eg. { "key1": "value1", "key2": "value2" }"""

    description: str
    """Will be passed down to the individual commits"""

    ending_before: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """Determines when the contract will stop creating recurring commits. optional"""

    hierarchy_configuration: CommitHierarchyConfiguration
    """Optional configuration for recurring commit/credit hierarchy access control"""

    name: str
    """displayed on invoices. will be passed through to the individual commits"""

    netsuite_sales_order_id: str
    """Will be passed down to the individual commits"""

    proration: Literal["NONE", "FIRST", "LAST", "FIRST_AND_LAST"]
    """Determines whether the first and last commit will be prorated.

    If not provided, the default is FIRST_AND_LAST (i.e. prorate both the first and
    last commits).
    """

    proration_rounding: RecurringCreditProrationRounding
    """Optional rounding configuration for prorated recurring credit amounts."""

    rate_type: Literal["COMMIT_RATE", "LIST_RATE"]
    """Whether the created commits will use the commit rate or list rate"""

    recurrence_frequency: Literal["MONTHLY", "QUARTERLY", "SEMI_ANNUAL", "ANNUAL", "WEEKLY", "DAILY"]
    """The frequency at which the recurring commits will be created.

    If not provided: - The commits will be created on the usage invoice frequency.
    If provided: - The period defined in the duration will correspond to this
    frequency. - Commits will be created aligned with the recurring commit's
    starting_at rather than the usage invoice dates. - Daily recurring commits have
    a limit of one per contract, and are unable to be created with seat-based
    subscriptions
    """

    rollover_fraction: float
    """Will be passed down to the individual commits.

    This controls how much of an individual unexpired commit will roll over upon
    contract transition. Must be between 0 and 1.
    """

    specifiers: Iterable[CommitSpecifierInput]
    """
    List of filters that determine what kind of customer usage draws down a commit
    or credit. A customer's usage needs to meet the condition of at least one of the
    specifiers to contribute to a commit's or credit's drawdown. This field cannot
    be used together with `applicable_product_ids` or `applicable_product_tags`.
    """

    subscription_config: RecurringCreditSubscriptionConfig
    """Attach a subscription to the recurring commit/credit."""

    temporary_id: str
    """
    A temporary ID that can be used to reference the recurring commit for commit
    specific overrides.
    """


class ResellerRoyaltyAwsOptions(TypedDict, total=False):
    aws_account_number: str

    aws_offer_id: str

    aws_payer_reference_id: str


class ResellerRoyaltyGcpOptions(TypedDict, total=False):
    gcp_account_id: str

    gcp_offer_id: str


class ResellerRoyalty(TypedDict, total=False):
    fraction: Required[float]

    netsuite_reseller_id: Required[str]

    reseller_type: Required[Literal["AWS", "AWS_PRO_SERVICE", "GCP", "GCP_PRO_SERVICE"]]

    starting_at: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]

    applicable_product_ids: SequenceNotStr[str]
    """Must provide at least one of applicable_product_ids or applicable_product_tags."""

    applicable_product_tags: SequenceNotStr[str]
    """Must provide at least one of applicable_product_ids or applicable_product_tags."""

    aws_options: ResellerRoyaltyAwsOptions

    ending_before: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]

    gcp_options: ResellerRoyaltyGcpOptions

    reseller_contract_value: float


class RevenueSystemConfiguration(TypedDict, total=False):
    """The revenue system configuration associated with a contract.

    Provide either an ID or the provider and delivery method.
    """

    delivery_method: Literal["direct_to_billing_provider"]
    """How revenue recognition records should be delivered to the revenue system.

    Do not specify if using revenue_system_configuration_id.
    """

    provider: Literal["netsuite"]
    """The system that is providing services for revenue recognition.

    Do not specify if using revenue_system_configuration_id.
    """

    revenue_system_configuration_id: str
    """The Metronome ID of the revenue system configuration.

    Use when a customer has multiple configurations with the same provider and
    delivery method. Otherwise, specify the provider and delivery_method.
    """


class ScheduledChargeScheduleRecurringSchedule(TypedDict, total=False):
    """Enter the unit price and quantity for the charge or instead only send the amount.

    If amount is sent, the unit price is assumed to be the amount and quantity is inferred to be 1.
    """

    amount_distribution: Required[Literal["DIVIDED", "DIVIDED_ROUNDED", "EACH"]]

    ending_before: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """RFC 3339 timestamp (exclusive)."""

    frequency: Required[Literal["MONTHLY", "QUARTERLY", "SEMI_ANNUAL", "ANNUAL"]]

    starting_at: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """RFC 3339 timestamp (inclusive)."""

    amount: float
    """Amount for the charge.

    Can be provided instead of unit_price and quantity. If amount is sent, the
    unit_price is assumed to be the amount and quantity is inferred to be 1.
    """

    quantity: float
    """Quantity for the charge.

    Will be multiplied by unit_price to determine the amount and must be specified
    with unit_price. If specified amount cannot be provided.
    """

    unit_price: float
    """Unit price for the charge.

    Will be multiplied by quantity to determine the amount and must be specified
    with quantity. If specified amount cannot be provided.
    """


class ScheduledChargeScheduleScheduleItem(TypedDict, total=False):
    timestamp: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """timestamp of the scheduled event"""

    amount: float
    """Amount for the charge.

    Can be provided instead of unit_price and quantity. If amount is sent, the
    unit_price is assumed to be the amount and quantity is inferred to be 1.
    """

    quantity: float
    """Quantity for the charge.

    Will be multiplied by unit_price to determine the amount and must be specified
    with unit_price. If specified amount cannot be provided.
    """

    unit_price: float
    """Unit price for the charge.

    Will be multiplied by quantity to determine the amount and must be specified
    with quantity. If specified amount cannot be provided.
    """


class ScheduledChargeSchedule(TypedDict, total=False):
    """Must provide either schedule_items or recurring_schedule."""

    credit_type_id: str
    """Defaults to USD (cents) if not passed."""

    do_not_invoice: bool
    """This field is only applicable to commit invoice schedules.

    If true, this schedule will not generate an invoice.
    """

    quantity_to_fiat_conversion_rate: float
    """Positive conversion rate from unused quantity units to the invoice currency.

    Must be greater than zero; zero-rate postpaid settlement is not supported.
    Required when adding quantity postpaid commits. Specify invoice amount or both
    unit_price and quantity; the invoice total must equal access quantity times this
    rate.
    """

    recurring_schedule: ScheduledChargeScheduleRecurringSchedule
    """Enter the unit price and quantity for the charge or instead only send the
    amount.

    If amount is sent, the unit price is assumed to be the amount and quantity is
    inferred to be 1.
    """

    schedule_items: Iterable[ScheduledChargeScheduleScheduleItem]
    """Either provide amount or provide both unit_price and quantity."""


class ScheduledCharge(TypedDict, total=False):
    product_id: Required[str]

    schedule: Required[ScheduledChargeSchedule]
    """Must provide either schedule_items or recurring_schedule."""

    custom_fields: Dict[str, str]
    """Custom fields to be added eg. { "key1": "value1", "key2": "value2" }"""

    name: str
    """displayed on invoices"""

    netsuite_sales_order_id: str
    """This field's availability is dependent on your client's configuration."""


class SpendTrackerApplicableSpendSpecifier(TypedDict, total=False):
    sources: Required[List[Literal["THRESHOLD_RECHARGE", "MANUAL"]]]

    spend_type: Required[Literal["COMMIT_PURCHASE"]]

    discounted: Literal["ANY", "DISCOUNTED_ONLY", "UNDISCOUNTED_ONLY"]
    """Filter by whether the spend was discounted. Defaults to ANY if omitted."""


class SpendTracker(TypedDict, total=False):
    alias: Required[str]
    """Human-readable identifier, unique per contract."""

    applicable_spend_specifiers: Required[Iterable[SpendTrackerApplicableSpendSpecifier]]

    credit_type_id: Required[str]

    reset_frequency: Required[Literal["BILLING_PERIOD"]]


class SubscriptionProrationRounding(TypedDict, total=False):
    decimal_places: Required[float]
    """Number of decimal places to round to.

    Applied directly to the stored monetary representation. Negative values round to
    powers of 10 (e.g., -2 rounds to nearest 100 in the stored unit. For USD, this
    means rounding to the nearest dollar).
    """

    rounding_method: Required[Literal["HALF_UP", "FLOOR", "CEILING"]]


class SubscriptionProration(TypedDict, total=False):
    invoice_behavior: Literal["BILL_IMMEDIATELY", "BILL_ON_NEXT_COLLECTION_DATE"]
    """
    Indicates how mid-period quantity adjustments are invoiced.
    **BILL_IMMEDIATELY**: Only available when collection schedule is `ADVANCE`. The
    quantity increase will be billed immediately on the scheduled date.
    **BILL_ON_NEXT_COLLECTION_DATE**: The quantity increase will be billed for
    in-arrears at the end of the period.
    """

    is_prorated: bool
    """Indicates if the partial period will be prorated or charged a full amount."""

    rounding: SubscriptionProrationRounding


class SubscriptionSubscriptionRate(TypedDict, total=False):
    billing_frequency: Required[Literal["MONTHLY", "QUARTERLY", "SEMI_ANNUAL", "ANNUAL", "WEEKLY"]]
    """Frequency to bill subscription with.

    Together with product_id, must match existing rate on the rate card.
    """

    product_id: Required[str]
    """Must be subscription type product"""


class SubscriptionBillingCycleConfig(TypedDict, total=False):
    anchor_date: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """The date to anchor the billing cycle to.

    If omitted, defaults to the contract's usage invoice billing cycle anchor date.
    """

    invoice_placement: Literal["ON_SCHEDULED_INVOICE", "ON_USAGE_INVOICE"]
    """
    Controls whether this subscription consolidates onto usage invoices or gets its
    own scheduled invoice. Defaults to ON_USAGE_INVOICE if omitted.
    """


class SubscriptionPaymentGateConfig(TypedDict, total=False):
    payment_gate_type: Required[Literal["STRIPE"]]
    """Gate access to the subscription based on successful collection of payment.

    Select STRIPE for Metronome to facilitate payment via Stripe.
    """

    tax_type: Literal["NONE", "STRIPE"]
    """Stripe tax is only supported for Stripe payment gateway.

    Select NONE if you do not wish Metronome to calculate tax on your behalf.
    Leaving this field blank will default to NONE.
    """


class SubscriptionSeatConfig(TypedDict, total=False):
    initial_seat_ids: Required[SequenceNotStr[str]]
    """The initial assigned seats on this subscription."""

    seat_group_key: Required[str]
    """
    The property name, sent on usage events, that identifies the seat ID associated
    with the usage event. For example, the property name might be seat_id or
    user_id. The property must be set as a group key on billable metrics and a
    presentation/pricing group key on contract products. This allows linked
    recurring credits with an allocation per seat to be consumed by only one seat's
    usage.
    """

    initial_unassigned_seats: float
    """The initial amount of unassigned seats on this subscription."""


class Subscription(TypedDict, total=False):
    collection_schedule: Required[Literal["ADVANCE", "ARREARS"]]

    proration: Required[SubscriptionProration]

    subscription_rate: Required[SubscriptionSubscriptionRate]

    billing_cycle_config: SubscriptionBillingCycleConfig

    custom_fields: Dict[str, str]
    """Custom fields to be added eg. { "key1": "value1", "key2": "value2" }"""

    description: str

    ending_before: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """Exclusive end time for the subscription.

    If not provided, subscription inherits contract end date.
    """

    initial_quantity: float
    """The initial quantity for the subscription.

    It must be non-negative value. Required if quantity_management_mode is
    QUANTITY_ONLY.
    """

    name: str

    payment_gate_config: SubscriptionPaymentGateConfig

    quantity_management_mode: Literal["SEAT_BASED", "QUANTITY_ONLY"]
    """Determines how the subscription's quantity is controlled.

    Defaults to QUANTITY_ONLY. **QUANTITY_ONLY**: The subscription quantity is
    specified directly on the subscription. `initial_quantity` must be provided with
    this option. Compatible with recurring commits/credits that use POOLED
    allocation. **SEAT_BASED**: Use when you want to pass specific seat identifiers
    (e.g. add user_123) to increment and decrement a subscription quantity, rather
    than directly providing the quantity. You must use a **SEAT_BASED** subscription
    to use a linked recurring credit with an allocation per seat. `seat_config` must
    be provided with this option.
    """

    seat_config: SubscriptionSeatConfig

    starting_at: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """Inclusive start time for the subscription.

    If not provided, defaults to contract start date
    """

    temporary_id: str
    """
    A temporary ID used to reference the subscription in recurring commit/credit
    subscription configs created within the same payload.
    """


class TransitionFutureInvoiceBehavior(TypedDict, total=False):
    trueup: Optional[Literal["REMOVE", "AS_IS"]]
    """Controls whether future trueup invoices are billed or removed.

    Default behavior is AS_IS if not specified.
    """


class Transition(TypedDict, total=False):
    from_contract_id: Required[str]

    type: Required[Literal["RENEWAL"]]
    """This field's available values may vary based on your client's configuration."""

    future_invoice_behavior: TransitionFutureInvoiceBehavior


class UsageStatementSchedule(TypedDict, total=False):
    frequency: Required[Literal["MONTHLY", "QUARTERLY", "SEMI_ANNUAL", "ANNUAL", "WEEKLY"]]

    billing_anchor_date: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """Required when using CUSTOM_DATE.

    This option lets you set a historical billing anchor date, aligning future
    billing cycles with a chosen cadence. For example, if a contract starts on
    2024-09-15 and you set the anchor date to 2024-09-10 with a MONTHLY frequency,
    the first usage statement will cover 09-15 to 10-10. Subsequent statements will
    follow the 10th of each month.
    """

    day: Literal["FIRST_OF_MONTH", "CONTRACT_START", "CUSTOM_DATE"]
    """If not provided, defaults to the first day of the month."""

    invoice_generation_starting_at: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """The date Metronome should start generating usage invoices.

    If unspecified, contract start date will be used. This is useful to set if you
    want to import historical invoices via our 'Create Historical Invoices' API
    rather than having Metronome automatically generate them.
    """

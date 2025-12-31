"""
Billing Tools Package

This package contains all billing-related tools for the Billing Executor sub-agent.
"""

from tools.billing.get_customer_account import get_customer_account
from tools.billing.select_accounts import select_accounts
from tools.billing.get_billing_summary import get_billing_summary
from tools.billing.get_invoice_details import get_invoice_details
from tools.billing.get_payment_history import get_payment_history


# All billing tools as a list
BILLING_TOOLS = [
    get_customer_account,
    select_accounts,
    get_billing_summary,
    get_invoice_details,
    get_payment_history,
]


def get_all_billing_tools() -> list:
    """Return all billing tools for the Billing Executor."""
    return BILLING_TOOLS.copy()


__all__ = [
    "BILLING_TOOLS",
    "get_all_billing_tools",
    "get_customer_account",
    "select_accounts",
    "get_billing_summary",
    "get_invoice_details",
    "get_payment_history",
]


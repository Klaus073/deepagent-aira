"""
Tool 3: Get Billing Summary

Retrieves billing summary for a specified account.
"""

from typing import Any

from langchain_core.tools import tool

from tools.billing.mock_data import MOCK_BILLING_SUMMARIES


@tool
def get_billing_summary(account_id: str) -> dict[str, Any]:
    """
    Retrieve billing summary for the specified account.
    
    This tool fetches the current billing summary including balance,
    due date, payment status, and last payment information.
    
    Args:
        account_id: The specific account ID to get billing summary for
        
    Returns:
        Dictionary containing billing summary:
        - current_balance: Amount currently owed
        - due_date: Payment due date
        - status: Payment status (paid/unpaid)
        - last_payment_date: Date of last payment
        - last_payment_amount: Amount of last payment
    """
    if account_id in MOCK_BILLING_SUMMARIES:
        return {
            "success": True,
            "data": MOCK_BILLING_SUMMARIES[account_id]
        }
    
    return {
        "success": False,
        "error": f"Billing summary not found for account '{account_id}'",
        "error_code": "BILLING_SUMMARY_NOT_FOUND"
    }


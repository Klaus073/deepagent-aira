"""
Tool 5: Get Payment History

Retrieves payment transaction history for a specified account.
"""

from typing import Any

from langchain_core.tools import tool

from tools.billing.mock_data import MOCK_PAYMENT_HISTORY


@tool
def get_payment_history(account_id: str) -> dict[str, Any]:
    """
    Retrieve complete payment transaction history for the specified account.
    
    This tool fetches the payment history including all past transactions,
    payment methods, and status.
    
    Args:
        account_id: The specific account ID to get payment history for
        
    Returns:
        Dictionary containing payment history:
        - transactions: List of payment transactions, each containing:
          - date: Payment date
          - amount: Payment amount
          - method: Payment method used
          - status: Transaction status
          - reference: Payment reference number
    """
    if account_id in MOCK_PAYMENT_HISTORY:
        transactions = MOCK_PAYMENT_HISTORY[account_id]
        total_paid = sum(t["amount"] for t in transactions)
        
        return {
            "success": True,
            "data": {
                "account_id": account_id,
                "transactions": transactions,
                "total_transactions": len(transactions),
                "total_amount_paid": total_paid
            }
        }
    
    return {
        "success": False,
        "error": f"No payment history found for account '{account_id}'",
        "error_code": "PAYMENT_HISTORY_NOT_FOUND"
    }


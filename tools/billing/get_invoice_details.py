"""
Tool 4: Get Invoice Details

Retrieves detailed invoice information for a specified account.
"""

from typing import Any

from langchain_core.tools import tool

from tools.billing.mock_data import MOCK_INVOICES


@tool
def get_invoice_details(account_id: str) -> dict[str, Any]:
    """
    Retrieve detailed invoice information for the specified account.
    
    This tool fetches detailed invoice data including line items,
    billing periods, and itemized charges.
    
    Args:
        account_id: The specific account ID to get invoice details for
        
    Returns:
        Dictionary containing invoice details:
        - invoices: List of invoice objects, each containing:
          - invoice_number: Unique invoice identifier
          - billing_period: Period covered by the invoice
          - total_amount: Total invoice amount
          - line_items: Itemized charges
          - status: Invoice payment status
    """
    if account_id in MOCK_INVOICES:
        return {
            "success": True,
            "data": {
                "account_id": account_id,
                "invoices": MOCK_INVOICES[account_id],
                "total_invoices": len(MOCK_INVOICES[account_id])
            }
        }
    
    return {
        "success": False,
        "error": f"No invoices found for account '{account_id}'",
        "error_code": "INVOICES_NOT_FOUND"
    }


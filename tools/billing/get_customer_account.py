"""
Tool 1: Get Customer Account

Retrieves customer account information based on account identifier.
"""

from typing import Any

from langchain_core.tools import tool

from tools.billing.mock_data import MOCK_CUSTOMERS


@tool
def get_customer_account(acc_id: str) -> dict[str, Any]:
    """
    Retrieve customer account information.
    
    This tool fetches the customer account details based on the provided
    account identifier. It returns customer information including name,
    email, and list of associated accounts.
    
    Args:
        acc_id: The customer account identifier (e.g., "ACC001")
        
    Returns:
        Dictionary containing customer account information including:
        - customer_id: Unique customer identifier
        - name: Customer's full name
        - email: Customer's email address
        - accounts: List of associated accounts
        - status: Account status (active/inactive)
    """
    if acc_id in MOCK_CUSTOMERS:
        return {
            "success": True,
            "data": MOCK_CUSTOMERS[acc_id]
        }
    
    return {
        "success": False,
        "error": f"Account with ID '{acc_id}' not found",
        "error_code": "ACCOUNT_NOT_FOUND"
    }


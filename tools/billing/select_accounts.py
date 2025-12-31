"""
Tool 2: Select Accounts

Selects appropriate account from multiple account options.
"""

from typing import Any

from langchain_core.tools import tool


@tool
def select_accounts(account_list: list[dict[str, Any]]) -> dict[str, Any]:
    """
    Select appropriate account from multiple account options.
    
    This selector tool helps choose the right account when a customer
    has multiple accounts. By default, it selects the first account
    or can be configured to select based on account type.
    
    Args:
        account_list: List of account dictionaries containing account details
        
    Returns:
        Dictionary containing the selected account information:
        - selected_account: The chosen account details
        - selection_reason: Why this account was selected
    """
    if not account_list:
        return {
            "success": False,
            "error": "No accounts provided for selection",
            "error_code": "EMPTY_ACCOUNT_LIST"
        }
    
    if len(account_list) == 1:
        return {
            "success": True,
            "selected_account": account_list[0],
            "selection_reason": "Only one account available"
        }
    
    # Default: select the first account
    selected = account_list[0]
    
    return {
        "success": True,
        "selected_account": selected,
        "selection_reason": f"Selected primary account: {selected.get('name', 'Unknown')}",
        "available_accounts": len(account_list),
        "other_accounts": account_list[1:]
    }


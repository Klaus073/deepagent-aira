"""
Mock Data for Billing Tools

This module contains mock data for testing billing operations.
Replace with actual database/API calls in production.
"""

# =============================================================================
# MOCK CUSTOMERS DATABASE
# =============================================================================

MOCK_CUSTOMERS = {
    "ACC001": {
        "customer_id": "CUST001",
        "name": "John Doe",
        "email": "john.doe@example.com",
        "accounts": [
            {"id": "ACC001-A", "type": "residential", "name": "Home Account"},
            {"id": "ACC001-B", "type": "business", "name": "Business Account"},
        ],
        "status": "active"
    },
    "ACC002": {
        "customer_id": "CUST002",
        "name": "Jane Smith",
        "email": "jane.smith@example.com",
        "accounts": [
            {"id": "ACC002-A", "type": "residential", "name": "Primary Account"},
        ],
        "status": "active"
    }
}

# =============================================================================
# MOCK BILLING SUMMARIES
# =============================================================================

MOCK_BILLING_SUMMARIES = {
    "ACC001-A": {
        "account_id": "ACC001-A",
        "current_balance": 150.75,
        "due_date": "2025-01-15",
        "status": "unpaid",
        "last_payment_date": "2024-12-15",
        "last_payment_amount": 125.50
    },
    "ACC001-B": {
        "account_id": "ACC001-B",
        "current_balance": 450.00,
        "due_date": "2025-01-20",
        "status": "unpaid",
        "last_payment_date": "2024-12-20",
        "last_payment_amount": 400.00
    },
    "ACC002-A": {
        "account_id": "ACC002-A",
        "current_balance": 0.00,
        "due_date": "2025-01-10",
        "status": "paid",
        "last_payment_date": "2024-12-28",
        "last_payment_amount": 85.25
    }
}

# =============================================================================
# MOCK INVOICES
# =============================================================================

MOCK_INVOICES = {
    "ACC001-A": [
        {
            "invoice_number": "INV-2024-001234",
            "billing_period": "2024-12-01 to 2024-12-31",
            "total_amount": 150.75,
            "line_items": [
                {"description": "Base Service Fee", "amount": 99.99},
                {"description": "Data Usage (50GB)", "amount": 25.00},
                {"description": "Equipment Rental", "amount": 15.00},
                {"description": "Taxes & Fees", "amount": 10.76}
            ],
            "status": "unpaid"
        }
    ],
    "ACC001-B": [
        {
            "invoice_number": "INV-2024-005678",
            "billing_period": "2024-12-01 to 2024-12-31",
            "total_amount": 450.00,
            "line_items": [
                {"description": "Business Plan Premium", "amount": 299.99},
                {"description": "Additional Lines (3)", "amount": 90.00},
                {"description": "Cloud Storage", "amount": 25.00},
                {"description": "Taxes & Fees", "amount": 35.01}
            ],
            "status": "unpaid"
        }
    ],
    "ACC002-A": [
        {
            "invoice_number": "INV-2024-009012",
            "billing_period": "2024-12-01 to 2024-12-31",
            "total_amount": 85.25,
            "line_items": [
                {"description": "Basic Service Fee", "amount": 59.99},
                {"description": "Data Usage (20GB)", "amount": 15.00},
                {"description": "Taxes & Fees", "amount": 10.26}
            ],
            "status": "paid"
        }
    ]
}

# =============================================================================
# MOCK PAYMENT HISTORY
# =============================================================================

MOCK_PAYMENT_HISTORY = {
    "ACC001-A": [
        {"date": "2024-12-15", "amount": 125.50, "method": "Credit Card", "status": "completed", "reference": "PAY-001234"},
        {"date": "2024-11-15", "amount": 130.25, "method": "Bank Transfer", "status": "completed", "reference": "PAY-001100"},
        {"date": "2024-10-15", "amount": 128.00, "method": "Credit Card", "status": "completed", "reference": "PAY-000998"},
    ],
    "ACC001-B": [
        {"date": "2024-12-20", "amount": 400.00, "method": "Bank Transfer", "status": "completed", "reference": "PAY-005678"},
        {"date": "2024-11-20", "amount": 425.50, "method": "Bank Transfer", "status": "completed", "reference": "PAY-005500"},
    ],
    "ACC002-A": [
        {"date": "2024-12-28", "amount": 85.25, "method": "Auto Pay", "status": "completed", "reference": "PAY-009012"},
        {"date": "2024-11-28", "amount": 82.50, "method": "Auto Pay", "status": "completed", "reference": "PAY-008900"},
        {"date": "2024-10-28", "amount": 80.00, "method": "Auto Pay", "status": "completed", "reference": "PAY-008800"},
    ]
}


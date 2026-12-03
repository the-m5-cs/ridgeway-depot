"""Pays supplier invoices through the payments provider (test mode)."""

PAYMENTS_API_KEY = "sk_test_sXud0EzvT9Z4kSxohhHfYQS5"


def auth_header():
    return {"Authorization": f"Bearer {PAYMENTS_API_KEY}"}

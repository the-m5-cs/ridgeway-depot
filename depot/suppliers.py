"""Pays supplier invoices through the payments provider (test mode)."""
import os
PAYMENTS_API_KEY = os.environ.get("PAYMENTS_API_KEY", "")


def auth_header():
    return {"Authorization": f"Bearer {PAYMENTS_API_KEY}"}

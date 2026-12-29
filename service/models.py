from datetime import date
from decimal import Decimal

from pydantic import BaseModel

class Invoice(BaseModel):
    is_invoice: bool
    supplier: str | None = None
    invoice_number: str | None = None
    invoice_date: date | None = None
    due_date: date | None = None
    currency: str | None = None
    subtotal: Decimal | None = None
    vat: Decimal | None = None
    total: Decimal | None = None

def find_problems(invoice: Invoice) -> list[str]:
    """Return business-rule problems. An empty list means no problems."""
    problems = []
    
    if not invoice.is_invoice:
        return []

    for k in ("subtotal", "vat", "total"):
        if getattr(invoice, k) is None:
            problems.append(f"{k} missing")
    if None not in (invoice.subtotal, invoice.vat, invoice.total):
        if abs(invoice.subtotal + invoice.vat - invoice.total) > Decimal("0.02"):
            problems.append("subtotal + VAT does not equal total")
    return problems


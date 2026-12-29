from models import find_problems, Invoice

def test_missing_vat_is_reported():
    invoice = Invoice(is_invoice=True, subtotal="435.00", total="474.15")
    assert find_problems(invoice) == ["vat missing"]

def test_wrong_total():
    invoice = Invoice(is_invoice=True, subtotal="150.00", vat="35", total="260.00")
    assert find_problems(invoice) == ["subtotal + VAT does not equal total"]

def test_correct_invoice():
    invoice = Invoice(is_invoice=True, subtotal="150.00", vat="35", total="185.00")
    assert find_problems(invoice) == []

def test_non_invoice():
    invoice = Invoice(is_invoice=False)
    assert find_problems(invoice) == []
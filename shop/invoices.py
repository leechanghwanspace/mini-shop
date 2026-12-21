from pathlib import Path

INVOICE_DIR = Path(__file__).parent / "invoices"


def read_invoice(filename):
    return (INVOICE_DIR / filename).read_bytes()

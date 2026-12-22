
from calculator import multiply

from app.invoices import calculate_gross_invoice_total
from app.config import VAT_RATE

import logging

logging.basicConfig(level=logging.ERROR)

invoicesa3 = [
    {
        "invoice_number": "INV-001",
        "supplier": "Supplier A",
        "net_amount": -5.0,
        "shipping_cost": 75.0
    },
    {
        "invoice_number": "INV-002",
        "supplier": "Supplier B",
        "net_amount": 120.0,
        "shipping_cost": - 50.0
    },
    {
        "invoice_number": "INV-003",
        "supplier": "Supplier C",
        "net_amount": 800.0,
        "shipping_cost": 0.0
    }
]





if __name__ == "__main__":
    ad = calculate_gross_invoice_total(invoicesa3, VAT_RATE)
    total = multiply(20, 30)
    print(total)
    print(ad)




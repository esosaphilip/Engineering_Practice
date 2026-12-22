

import logging

logger = logging.getLogger(__name__)

def calculate_vat(vat_percentage: float, invoice: dict) -> float:
     net_amount = invoice["net_amount"]
     vat = (vat_percentage / 100) * net_amount
     return vat


def validate_invoice(invoice: dict) -> bool:
    if invoice["net_amount"] <= 0:
        raise ValueError("Net amount must be greater than zero")

    if invoice["shipping_cost"] < 0:
        raise ValueError("Shipping cost cannot be negative")

    if not invoice["invoice_number"].strip():
        raise ValueError("Invoice number cannot be empty")

    return True


def calculate_single_invoice_gross(invoice: dict, vat_percentage: float) -> float:

    validate_invoice(invoice)
    vat_amount = calculate_vat(vat_percentage, invoice)

    net_amount = invoice["net_amount"]
    shipping_cost = invoice["shipping_cost"]

    total_single_invoice = vat_amount + net_amount + shipping_cost

    return total_single_invoice


def calculate_gross_invoice_total(invoices: list[dict], vat_percentage: float) -> dict:
    total_gross = 0.0
    processed_count = 0
    failed_invoices = []


    for invoice in invoices:
        try:
            total_gross += calculate_single_invoice_gross(invoice, vat_percentage)
            processed_count += 1
        except ValueError as error:

            #print(f"Skipping {invoice['invoice_number']}: {error}")
            logger.warning(f"Skipping {invoice['invoice_number']}: {error}")
            failed_invoices.append({

                "invoice_number": invoice['invoice_number'],
                "error": str(error)

                })

    return {
        "total_gross": total_gross,
        "processed": processed_count,
        "failed_invoices": failed_invoices,
        "failed_count": len(failed_invoices)
    }


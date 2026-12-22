from app.invoices import (
    calculate_vat,
    calculate_single_invoice_gross,
    validate_invoice, 
)

from app.discounts import calculate_discount
import pytest


@pytest.fixture
def invoice_normal():
    invoice = {
            "invoice_number": "INV-001",
            "net_amount": 1000.0,
            "shipping_cost": 50.0 
            }
    return invoice

@pytest.fixture    
def invoice_a():
    invoice_a = {
         "invoice_number": "INV-004",
         "net_amount": -100.0,
         "shipping_cost": 50
        }
    return invoice_a
   
@pytest.fixture
def invoice_c():
    invoice_c = {
          "invoice_number": "",
          "net_amount": 100.0,
          "shipping_cost": 50
        }
    return invoice_c

# Test A — Invalid net amount

@pytest.mark.parametrize("net_amount", [-100, -50, -1, 0])
def test_validate_invoice_rejects_invalid_net_amount(net_amount):

    invoice = {
        "invoice_number": "INV-001",
        "net_amount": net_amount,
        "shipping_cost": 50
    }

    with pytest.raises(ValueError) as error:
        validate_invoice(invoice)

    assert str(error.value) == "Net amount must be greater than zero"
   

# Test B — Invalid shipping cost
@pytest.mark.parametrize("shipping_cost", [-100, -50, -1])
def test_validate_invoice_rejects_negative_shipping_cost(shipping_cost):
    invoice_b = {
      "invoice_number": "INV-005",
      "net_amount": 100.0,
      "shipping_cost": shipping_cost

   }

    with pytest.raises(ValueError) as error:
     validate_invoice(invoice_b)

    assert str(error.value) == "Shipping cost cannot be negative"

# Test C — Empty invoice number
# @pytest.mark.parametrize("invoice_number", [])
def test_validate_invoice_rejects_empty_invoice_number(invoice_c):
    with pytest.raises(ValueError) as error:
     validate_invoice(invoice_c)


    assert str(error.value) == "Invoice number cannot be empty"



def test_calculate_vat(invoice_normal):
    
    vat_percentage = 19
    result = calculate_vat(vat_percentage, invoice_normal)
    assert result == 190


def test_invoice_total(invoice_normal):
    
    result = calculate_single_invoice_gross(invoice_normal, 19)

    assert result == 1240



@pytest.fixture
def team():
    return {"name": "Lagos FC", "points": 10}

def test_win_adds_three_points(team):
    team["points"] += 3
    assert team["points"] == 13

def test_team_starts_with_ten_points(team):
    assert team["points"] == 10

@pytest.fixture
def cart():
    print("\nmaking a new cart")
    return {"total": 100}


def test_add_item(cart):
    cart["total"] += 50
    assert cart["total"] == 150

def test_discount(cart):
    result = cart["total"] * 0.9

    assert result == 90


def test_cart_starts_at_100(cart):
    assert cart["total"] == 100



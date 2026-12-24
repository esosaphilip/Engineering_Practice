

import pytest

from coffeeshop import make_batch_order, make_order
from models import Order





@pytest.fixture(autouse=True)
def shop_is_open(monkeypatch):
    # the opening-hours check does nothing during tests
    monkeypatch.setattr("coffeeshop.validate_open_hours", lambda: None)




@pytest.fixture
def batch_order():
    batch = [
        {
               "item": "Coffee Large",
               "quantity": 2,
               "price": 20.0
        },

        {
               "item": "Machiato Large",
               "quantity": -2,
               "price": 10.0
        }
    ]
    return batch

def test_make_order_rejects_zero_or_negative_quantity():
    # call make_order directly with quantity -2
    with pytest.raises(ValueError) as error:
     make_order("Espresso", -2, 3.0)

    # check the error message
    assert str(error.value) == "please add Quantity."


def test_batch_order_report(batch_order):
    # call make_batch_order with the fixture
    result = make_batch_order(batch_order)
    # check the report: total 40, and the failed order
    assert result["total"] == 40
    assert result["failed_orders"] == [{"item": "Machiato Large", "error": "please add Quantity." }]


def test_create_order():
   with pytest.raises(ValueError) as error:
    Order("Latte", 0, 4.5)

   assert  str(error.value) == "please add Quantity."
   


from app.discounts import calculate_discount
import pytest

@pytest.mark.parametrize(
    "price, discount_percentage, expected",
    [
        (100, 20, 80),
        (100, 0, 100),
        (100, 100, 0),
    ]
)
def test_calculate_discount(price, discount_percentage, expected):
    result = calculate_discount(price, discount_percentage)
    assert result == expected



@pytest.mark.parametrize(
    "price, discount_percentage, expected_message",
    [

       (100, 150, "discount must not be greater than 100."),
       (-100, 20, "Price must be greater than zero."),
        (50, -5, "discount percentage must be greater than zero.")
        
    ]
)
def test_calculate_discount_rejects_invalid_input(price, discount_percentage, expected_message):

    with pytest.raises(ValueError) as error:
        calculate_discount(price, discount_percentage) 

    assert str(error.value) == expected_message     


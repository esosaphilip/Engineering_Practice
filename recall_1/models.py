
from dataclasses import dataclass


@dataclass
class Order:
    item: str
    quantity: int
    price: float


    def __post_init__(self):
        if self.quantity <= 0:
                raise ValueError("please add Quantity.")
        if self.price < 0:
                raise ValueError("please enter the correct price.")


    def totals(self, quantity, price):
          price = self.price 
          quantity = self.quantity

          return price * quantity

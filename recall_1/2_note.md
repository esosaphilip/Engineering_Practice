Dataclasses

The problem with dicts:

python
order = {"item": "Latte", "quantity": 2, "price": 4.5}
order["quantiy"]          # typo → KeyError, but only when this line runs

A dict has no fixed shape. Python, VS Code and your teammates can't see which keys an order must have, so mistakes only show up at runtime.

A dataclass keeps the shape of the data, and __post_init__ lets you validate it at the moment it is created.


A dataclass describes the shape once:


python
from dataclasses import dataclass

@dataclass
class Member:
    name: str
    age: int
    active: bool = True          # default value

    def __post_init__(self):     # runs automatically right after creation
        if self.age < 16:
            raise ValueError("Members must be at least 16.")

    def label(self) -> str:      # a method: a function that belongs to the object
        return f"{self.name} ({self.age})"


m = Member("Ada", 30)
m.age                # 30, written with a dot, not ["age"]
m.label()            # 'Ada (30)'
print(m)             # Member(name='Ada', age=30, active=True)
Member("Ada", 30) == Member("Ada", 30)   # True
Member("Tim", 12)    # ValueError, so an invalid member can't even exist
@dataclass writes the boring parts for you: creating the object, printing it, comparing two of them.
A typo like m.agee is underlined by VS Code before you run anything.
Remember: type hints are not checked at runtime. Member("Ada", "thirty") still works. That's why validation goes in __post_init__.
Your task (in recall_1)
Create models.py with an Order dataclass: item: str, quantity: int, price: float.
Move your validation into __post_init__, with the same error messages.
Add a method total() that returns quantity × price.
Change make_order so it creates an Order and returns order.total(). Keep the opening-hours check where it is.
Add one test: creating Order("Latte", 0, 4.5) raises "please add Quantity.".

Expected: 3 passed. Your two old tests must still pass without changes. That proves the refactor didn't break anything.

Why question: before, an invalid order could exist as a dict until something checked it. Now it can't even be created. Why is that safer?

Send me models.py, the changed make_order, the new test, the pytest output and your answer, all in one message.
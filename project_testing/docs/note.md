Great. Let's properly learn **pytest from the beginning**. We will not just memorise commands; I want you to understand what happens when you run a test.

# **Lesson: Introduction to pytest**

## **1. What do we need pytest for?**

Imagine you are developing a purchasing application.

You have a function that calculates discounts, another that calculates VAT, and another that calculates invoice totals.

As the application grows, you might have 50, 100 or 200 functions.

You cannot realistically test every function manually every time you change your code.

Pytest helps you automate this process.

For example:

- You change the VAT calculation.
- You run your tests.
- Pytest checks whether the expected behaviour still works.
- If something breaks, it reports which test failed.

This is called **automated testing**.

## **2. Installing pytest**

Pytest is an external Python package. It does not come automatically with every Python installation.

In your terminal, activate your project's virtual environment and run:

```
python -m pip install pytest
```

Why `python -m pip` instead of simply `pip`?

It helps ensure that you install pytest into the Python environment associated with the `python` command you are using.

Check the installation:

```
python -m pytest --version
```

You should see a version number.

## **3. Understanding test-file naming**

Imagine your project has this structure:

**purchasing_app/**

discount.py

Application code

test_discount.py

Test code

The two files have different responsibilities.

**discount.py** contains the actual application functionality:

```
def calculate_discount(price: float, discount_percentage: float) -> float:    discount = price * (discount_percentage / 100)    return price - discount
```

**test_discount.py** contains tests for that functionality:

```
from discount import calculate_discountdef test_calculate_discount():    result = calculate_discount(500, 20)    assert result == 400
```

Notice something important:

We import the function from `discount.py`.

We don't need to copy the function into the test file. We are testing the actual application code.

## **4. How does pytest discover tests?**

By default, pytest looks for:

- Files named `test_*.py` or `*_test.py`.
- Functions whose names start with `test_`.
- Test classes named `Test...` (without an `__init__` method), containing methods named `test_...`.

For example:

```
def test_calculate_discount():    
assert calculate_discount(500, 20) == 400
```

This function can be discovered by pytest.

But this one will not be discovered as a test function by default:

```
def calculate_discount_test():    assert calculate_discount(500, 20) == 400
```

The function name does not follow the default naming convention.

## **5. Running your tests**

From the project directory, execute:

```
python -m pytest
```

Pytest discovers and runs the tests.

You can also run:

```
python -m pytest -v
```

`-v` means verbose. It gives you more detail about each test.

## **6. Your practical exercise**

Let's build this yourself rather than just reading examples.

Create a folder called `pytest_practice` with these two files:

**File 1:&#x20;**`discount.py`

Implement this function yourself:

```
def calculate_discount(price: float, discount_percentage: float) -> float:    # Your implementation    pass
```

Requirements:

- Calculate the discount amount.
- Subtract the discount from the original price.
- Return the final price.

**File 2:&#x20;**`test_discount.py`

Write two tests:

| Test | Original price | Discount | Expected result |
| ---- | -------------- | -------- | --------------- |
| A    | €500           | 20%      | €400            |
| B    | €200           | 25%      | €150            |

Import the function from `discount.py`, then write the two test functions.

Run:

```
python -m pytest -v
```

**Send me your two files and the terminal output.**

I will review your file structure, imports, test discovery and assertions. We will only move forward when you understand how pytest finds and executes your tests.
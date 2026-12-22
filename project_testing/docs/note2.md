You have learned an important engineering principle:

**A test suite should detect when a developer accidentally breaks an important business rule.**

Now let's move to our next topic.

# **Lesson: Python modules and project structure**

## **1. The problem we want to solve**

Imagine you are building a library management application.

Initially, you might put everything into one file:

```
library_app/
└── main.py
```

As the application grows, `main.py` could contain:

- Book registration
- Member registration
- Borrowing logic
- Returning logic
- Input validation
- Database operations
- Reporting

This becomes difficult to maintain, test and understand.

Professional applications separate responsibilities into different modules.

## **2. What is a Python module?**

A **module is simply a Python file** containing code that can be imported and reused by another Python file.

For example:

**library_app/**

**main.py**

Application entry point

**library.py**

Borrowing and returning logic

**validation.py**

Validation rules

Each `.py` file is a module.

## **3. How do modules communicate?**

Suppose `library.py` contains:

```
def borrow_book(book, member):    print("Book borrowed successfully")
```

Your `main.py` can import that function:

```
from library import borrow_bookborrow_book(book, member)
```

Let's understand the import:

| Part                 | Meaning                                   |
| -------------------- | ----------------------------------------- |
| `from library`       | Look inside the `library.py` module       |
| `import borrow_book` | Bring in the function named `borrow_book` |
| `borrow_book(...)`   | Call the imported function                |

Python makes the function available to `main.py`. You don't need to copy its implementation.

## **4. Your practical exercise**

Create a new folder called `module_practice` with these two files:

```
module_practice/
├── main.py
└── calculator.py
```

**In&#x20;**`calculator.py`**,** write a function that multiplies two numbers and returns the result.

**In&#x20;**`main.py`**,** import that function and call it with:

- Price: 250
- Quantity: 4

Expected output:

```
1000
```

### **Your task**

Implement both files yourself. Don't copy the complete solution from me.

When you're finished, share both files' code.

I'll review:

1. Whether the import is correct.
2. Whether the function is properly defined.
3. Whether the execution flow makes sense.

**Important:** We're learning to organise code, not just make two files. The goal is to understand how separate parts of a real application work together.




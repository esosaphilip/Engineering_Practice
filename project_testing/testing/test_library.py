from library import (
    validate_borrow,
    borrow_book
)
import pytest

@pytest.fixture
def book():
    book = {
      "title": "flying duck",
      "available_copies": 25
     }

    return book


@pytest.fixture
def member():
    member = {
        "name": "james",
        "number_of_borrowed_books": 1
    }
    return member

def test_borrow_number_of_books_borrowed(book, member):
    result = borrow_book(book, member)
    
    assert result["number_of_books_borrowed"] == 2

@pytest.mark.parametrize("available_copies, expected_numbers", [(1, 0), (25, 24)])
def test_borrow_available_copies(member, available_copies, expected_numbers):
    book = {"title": "flying duck", "available_copies": available_copies}
    result = borrow_book(book, member)
    assert result["available_copies"] == expected_numbers

def test_validate_messages():
    member = {
            "name": "james",
            "number_of_borrowed_books": 3
    }
    book = {
           "title": "flying duck",
           "available_copies": 25
        }
    with pytest.raises(ValueError) as error:
        borrow_book(book, member)

    assert  str(error.value) == "Members are not allowed to borrow more than 3 Books"  

def test_borrow_book_rejects_member_at_limit(book):
    member = {
        "name": "James",
        "number_of_borrowed_books": 3
    }

    with pytest.raises(ValueError):
        borrow_book(book, member)

    assert member["number_of_borrowed_books"] == 3
    assert book["available_copies"] == 25
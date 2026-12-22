import pytest


def validate_borrow(book_borrow: dict, mem: dict):
    if book_borrow["available_copies"] <= 0:
        raise ValueError("No copies left, can't be borrowed")
    if mem["number_of_borrowed_books"] >= 3:
        raise ValueError("Members are not allowed to borrow more than 3 Books")



def borrow_book(book_borrow: dict, member: dict ):
    validate_borrow(book_borrow, member)
    member["number_of_borrowed_books"] += 1
    book_borrow["available_copies"] -= 1

    return {
        "borrower": member["name"],
        "number_of_books_borrowed": member["number_of_borrowed_books"],
        "available_copies": book_borrow["available_copies"]
        }

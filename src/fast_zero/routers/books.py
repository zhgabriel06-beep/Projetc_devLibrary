import re
from http import HTTPStatus

from fastapi import APIRouter, Depends, HTTPException
from fastapi.testclient import TestClient
from sqlalchemy import select

from fast_zero.database import Session, get_session
from fast_zero.models import Book
from fast_zero.schemas import BookPublic, BookSchema

router = APIRouter(prefix='/books', tags=['Books'])


@router.post('/', status_code=HTTPStatus.CREATED, response_model=BookPublic)
def create_book(book: BookSchema, session: Session = Depends(get_session)):
    """
    Create a new book in the database.

    Args:
        book (BookSchema): The book data to be created.
        session (Session): The database session.

    Returns:
        BookPublic: The created book data.
    """
    db_book = session.scalar(select(Book).where(Book.title == book.title))
    if db_book:
        raise HTTPException(
            status_code=HTTPStatus.CONFLICT, detail='Book already exists'
        )

    new_book = Book(**book.model_dump())
    session.add(new_book)
    session.commit()
    session.refresh(new_book)

    return new_book


@router.get('/{book_id}', status_code=HTTPStatus.OK, response_model=BookPublic)
def get_book(book_id: int, session: Session = Depends(get_session)):
    """
    Retrieve a book by its ID.

    Args:
        book_id (int): The ID of the book to retrieve.
        session (Session): The database session.

    Returns:
        BookPublic: The retrieved book data.
    """
    book = session.scalar(select(Book).where(Book.id == book_id))
    if not book:
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND, detail='Book not found'
        )

    return book


@router.get('/', status_code=HTTPStatus.OK, response_model=list[BookPublic])
def get_all_books(session: Session = Depends(get_session)):
    """
    Retrieve all books from the database.

    Args:
        session (Session): The database session.
    Returns:
        list[BookPublic]: A list of all books in the database.
    """
    books = session.scalars(select(Book)).all()
    return books


@router.delete('/{book_id}', status_code=HTTPStatus.OK)
def delete_book(book_id: int, session: Session = Depends(get_session)):
    """
    Delete a book by its ID.

    Args:
        book_id (int): The ID of the book to delete.
        session (Session): The database session.

    Returns:
    dict: A message indicating the success of the operation.
    """
    book = session.scalar(select(Book).where(Book.id == book_id))
    if not book:
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND, detail='Book not found'
        )

    session.delete(book)
    session.commit()
    return {'message': 'Book deleted successfully'}

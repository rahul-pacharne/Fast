from typing import Annotated

from fastapi import FastAPI, APIRouter, Depends, HTTPException
from Models.bookmodel import Book
from sqlmodel import Field, Session, SQLModel, create_engine, select
from database import create_db_and_tables, get_session

SessionDep = Annotated[Session, Depends(get_session)]
app = FastAPI()




@app.on_event("startup")
def on_startup():
    create_db_and_tables()


books = [{"id": 1, "name": "book1"},{"id":1, "name": "book2"}, {"id":3, "name": "book3"}]
@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.post("/v1/books/")
def create_book(book: Book, session: SessionDep) -> Book:
    session.add(book)
    session.commit()
    session.refresh(book)
    return book


@app.get("/v1/books/{book_id}")
def get_book(book_id: int, session: SessionDep) -> Book:
    book = session.get(Book, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

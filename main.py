from fastapi import FastAPI, HTTPException, Depends, status
from sqlmodel import Session, select
from typing import List

from database.session import create_db_and_tables, get_session
from models.book import Book, BookCreate, BookRead, BookUpdate

app = FastAPI(title="Bookstore API")

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

# CREATE
@app.post("/books", response_model=BookRead, status_code=status.HTTP_201_CREATED)
def create_book(book: BookCreate, session: Session = Depends(get_session)):
    db_book = Book.from_orm(book)
    session.add(db_book)
    session.commit()
    session.refresh(db_book)
    return db_book

# READ ALL
@app.get("/books", response_model=List[BookRead])
def read_books(session: Session = Depends(get_session)):
    books = session.exec(select(Book)).all()
    return books

# READ ONE
@app.get("/books/{book_id}", response_model=BookRead)
def read_book(book_id: int, session: Session = Depends(get_session)):
    book = session.get(Book, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

# UPDATE
@app.put("/books/{book_id}", response_model=BookRead)
def update_book(book_id: int, book_update: BookUpdate, session: Session = Depends(get_session)):
    db_book = session.get(Book, book_id)
    if not db_book:
        raise HTTPException(status_code=404, detail="Book not found")
    
    book_data = book_update.dict(exclude_unset=True)
    for key, value in book_data.items():
        setattr(db_book, key, value)
        
    session.add(db_book)
    session.commit()
    session.refresh(db_book)
    return db_book

# DELETE
@app.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id: int, session: Session = Depends(get_session)):
    book = session.get(Book, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    session.delete(book)
    session.commit()
    return None
from fastapi import FastAPI, HTTPException, status, Query
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="Book API")

books = []
counter = 1

class Book(BaseModel):
    id: int
    title: str
    author: str
    year: int
    
class BookCreate(BaseModel):
    title: str
    author: str
    year: int
    
class BookUpdate(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    year: Optional[int] = None
    
    
@app.get("/books", response_model=List[Book], tags=["Books"])
def get_books(author: Optional[str] = Query(None, description="Фильтр по автору")):
    if author:
        filtered_books = [book for book in books if book.author.lower() == author.lower()]
        return filtered_books
    return books

@app.get("/books/{book_id}", response_model=Book, tags=["Books"])
async def get_book(book_id: int):
    for book in books:
        if book.id == book_id:
            return book
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Книга с ID #{book_id} не найдена"
    )


@app.post("/books", response_model=Book, status_code=status.HTTP_201_CREATED, tags=["Books"])
async def create_book(book: BookCreate):
    global counter
    
    new_book = Book(
        id=counter,
        title=book.title,
        author=book.author,
        year=book.year
    )
    books.append(new_book)
    counter += 1
    return new_book


@app.put("/books/{book_id}", response_model=Book, tags=["Books"])
async def update_book(book_id: int, book_update: BookUpdate):
    for idx, book in enumerate(books):
        if book.id == book_id:
            if book_update.title is not None:
                books[idx].title = book_update.title
            if book_update.author is not None:
                books[idx].author = book_update.author
            if book_update.year is not None:
                books[idx].year = book_update.year
            return books[idx]
    
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Книга с ID {book_id} не найдена"
    )
    
    
@app.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Books"])
async def delete_book(book_id: int):
    for idx, book in enumerate(books):
        if book.id == book_id:
            books.pop(idx)
            return None
    
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Книга с ID {book_id} не найдена"
    )
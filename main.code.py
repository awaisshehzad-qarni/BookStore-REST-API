from fastapi import FastAPI, HTTPException, Query, status
from pydantic import BaseModel, Field

app = FastAPI(
    title="BookStore REST API",
    description="An asynchronous CRUD API with Pydantic validation.",
    version="1.0.0",
)


class Book(BaseModel):
    title: str = Field(min_length=2, max_length=100)
    author: str = Field(min_length=2, max_length=100)
    price: float = Field(gt=0)
    available: bool = True


class BookResponse(Book):
    id: int


# Temporary in-memory storage. Data resets when the server restarts.
books: dict[int, BookResponse] = {}
next_id = 1


@app.post("/books", response_model=BookResponse,
          status_code=status.HTTP_201_CREATED, tags=["Books"])
async def create_book(book: Book):
    global next_id
    new_book = BookResponse(id=next_id, **book.model_dump())
    books[next_id] = new_book
    next_id += 1
    return new_book


@app.get("/books", response_model=list[BookResponse], tags=["Books"])
async def get_books(
    title: str | None = Query(default=None),
    author: str | None = Query(default=None),
):
    result = list(books.values())
    if title:
        result = [b for b in result if title.lower() in b.title.lower()]
    if author:
        result = [b for b in result if author.lower() in b.author.lower()]
    return result


@app.get("/books/{book_id}", response_model=BookResponse, tags=["Books"])
async def get_book(book_id: int):
    if book_id not in books:
        raise HTTPException(status_code=404, detail="Book not found")
    return books[book_id]


@app.put("/books/{book_id}", response_model=BookResponse, tags=["Books"])
async def update_book(book_id: int, book: Book):
    if book_id not in books:
        raise HTTPException(status_code=404, detail="Book not found")
    updated_book = BookResponse(id=book_id, **book.model_dump())
    books[book_id] = updated_book
    return updated_book


@app.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT,
            tags=["Books"])
async def delete_book(book_id: int):
    if book_id not in books:
        raise HTTPException(status_code=404, detail="Book not found")
    del books[book_id]
    return None

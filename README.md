# BookStore REST API

An asynchronous CRUD REST API built with FastAPI and Pydantic.

## Features
- Create books: `POST /books`
- List and filter books: `GET /books`
- Get one book: `GET /books/{book_id}`
- Update a book: `PUT /books/{book_id}`
- Delete a book: `DELETE /books/{book_id}`
- Pydantic request validation
- Interactive Swagger documentation at `/docs`

## Requirements
- Python 3.10 or newer

## Run locally
Open a terminal in this folder and run:

```bash
python -m pip install -r requirements.txt
uvicorn main:app --reload
```

Then open http://127.0.0.1:8000/docs

## Example request body
Use this JSON with `POST /books`:

```json
{
  "title": "Python for Beginners",
  "author": "John Smith",
  "price": 1500,
  "available": true
}
```

## Note
This starter project uses temporary in-memory storage. Books are cleared when the server restarts.

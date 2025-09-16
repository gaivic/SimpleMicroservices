from __future__ import annotations

import os
import socket
from datetime import datetime

from typing import Dict, List
from uuid import UUID

from fastapi import FastAPI, HTTPException
from fastapi import Query, Path
from typing import Optional

from models.book import BookCreate, BookRead, BookUpdate
from models.author import AuthorCreate, AuthorRead, AuthorUpdate
from models.health import Health

port = int(os.environ.get("FASTAPIPORT", 8000))

# -----------------------------------------------------------------------------
# Fake in-memory "databases"
# -----------------------------------------------------------------------------
books: Dict[UUID, BookRead] = {}
authors: Dict[UUID, AuthorRead] = {}

app = FastAPI(
    title="Library Management API",
    description="Demo FastAPI app using Pydantic v2 models for Books and Authors",
    version="0.1.0",
)

# -----------------------------------------------------------------------------
# Author endpoints
# -----------------------------------------------------------------------------

def make_health(echo: Optional[str], path_echo: Optional[str]=None) -> Health:
    return Health(
        status=200,
        status_message="OK",
        timestamp=datetime.utcnow().isoformat() + "Z",
        ip_address=socket.gethostbyname(socket.gethostname()),
        echo=echo,
        path_echo=path_echo
    )

@app.get("/health", response_model=Health)
def get_health_no_path(echo: str | None = Query(None, description="Optional echo string")):
    # Works because path_echo is optional in the model
    return make_health(echo=echo, path_echo=None)

@app.get("/health/{path_echo}", response_model=Health)
def get_health_with_path(
    path_echo: str = Path(..., description="Required echo in the URL path"),
    echo: str | None = Query(None, description="Optional echo string"),
):
    return make_health(echo=echo, path_echo=path_echo)

@app.post("/authors", response_model=AuthorRead, status_code=201)
def create_author(author: AuthorCreate):
    # Each author gets its own UUID; stored as AuthorRead
    author_read = AuthorRead(**author.model_dump())
    authors[author_read.id] = author_read
    return author_read

@app.get("/authors", response_model=List[AuthorRead])
def list_authors(
    first_name: Optional[str] = Query(None, description="Filter by first name"),
    last_name: Optional[str] = Query(None, description="Filter by last name"),
    nationality: Optional[str] = Query(None, description="Filter by nationality"),
    genre: Optional[str] = Query(None, description="Filter by genre"),
):
    results = list(authors.values())

    if first_name is not None:
        results = [a for a in results if a.first_name == first_name]
    if last_name is not None:
        results = [a for a in results if a.last_name == last_name]
    if nationality is not None:
        results = [a for a in results if a.nationality == nationality]
    if genre is not None:
        results = [a for a in results if any(g == genre for g in a.genres)]

    return results

@app.get("/authors/{author_id}", response_model=AuthorRead)
def get_author(author_id: UUID):
    if author_id not in authors:
        raise HTTPException(status_code=404, detail="Author not found")
    return authors[author_id]

@app.patch("/authors/{author_id}", response_model=AuthorRead)
def update_author(author_id: UUID, update: AuthorUpdate):
    if author_id not in authors:
        raise HTTPException(status_code=404, detail="Author not found")
    stored = authors[author_id].model_dump()
    stored.update(update.model_dump(exclude_unset=True))
    authors[author_id] = AuthorRead(**stored)
    return authors[author_id]

# -----------------------------------------------------------------------------
# Book endpoints
# -----------------------------------------------------------------------------
@app.post("/books", response_model=BookRead, status_code=201)
def create_book(book: BookCreate):
    # Each book gets its own UUID; stored as BookRead
    book_read = BookRead(**book.model_dump())
    books[book_read.id] = book_read
    return book_read

@app.get("/books", response_model=List[BookRead])
def list_books(
    title: Optional[str] = Query(None, description="Filter by book title"),
    author_id: Optional[UUID] = Query(None, description="Filter by author ID"),
    genre: Optional[str] = Query(None, description="Filter by genre"),
    min_price: Optional[float] = Query(None, description="Filter by minimum price"),
    max_price: Optional[float] = Query(None, description="Filter by maximum price"),
    available_only: Optional[bool] = Query(False, description="Show only books with available copies"),
):
    results = list(books.values())

    if title is not None:
        results = [b for b in results if title.lower() in b.title.lower()]
    if author_id is not None:
        results = [b for b in results if b.author_id == author_id]
    if genre is not None:
        results = [b for b in results if b.genre and genre.lower() in b.genre.lower()]
    if min_price is not None:
        results = [b for b in results if b.price and float(b.price) >= min_price]
    if max_price is not None:
        results = [b for b in results if b.price and float(b.price) <= max_price]
    if available_only:
        results = [b for b in results if b.available_copies > 0]

    return results

@app.get("/books/{book_id}", response_model=BookRead)
def get_book(book_id: UUID):
    if book_id not in books:
        raise HTTPException(status_code=404, detail="Book not found")
    return books[book_id]

@app.patch("/books/{book_id}", response_model=BookRead)
def update_book(book_id: UUID, update: BookUpdate):
    if book_id not in books:
        raise HTTPException(status_code=404, detail="Book not found")
    stored = books[book_id].model_dump()
    stored.update(update.model_dump(exclude_unset=True))
    books[book_id] = BookRead(**stored)
    return books[book_id]

# -----------------------------------------------------------------------------
# Root
# -----------------------------------------------------------------------------
@app.get("/")
def root():
    return {"message": "Welcome to the Book/Author API. See /docs for OpenAPI UI."}

# -----------------------------------------------------------------------------
# Entrypoint for `python main.py`
# -----------------------------------------------------------------------------
if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)

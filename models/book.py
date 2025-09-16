from __future__ import annotations

from typing import Optional
from uuid import UUID, uuid4
from datetime import datetime
from pydantic import BaseModel, Field
from decimal import Decimal


class BookBase(BaseModel):
    title: str = Field(
        ...,
        description="Book title.",
        json_schema_extra={"example": "The Great Gatsby"},
    )
    author_id: UUID = Field(
        ...,
        description="Reference to the author who wrote this book.",
        json_schema_extra={"example": "550e8400-e29b-41d4-a716-446655440000"},
    )
    genre: Optional[str] = Field(
        None,
        description="Primary genre of the book.",
        json_schema_extra={"example": "Fiction"},
    )
    price: Optional[Decimal] = Field(
        None,
        description="Price of the book in USD.",
        json_schema_extra={"example": "15.99"},
        ge=0
    )
    available_copies: int = Field(
        default=0,
        description="Number of available copies in the library.",
        json_schema_extra={"example": 5},
        ge=0
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "title": "The Great Gatsby",
                    "author_id": "550e8400-e29b-41d4-a716-446655440000",
                    "genre": "Fiction",
                    "price": "15.99",
                    "available_copies": 5,
                }
            ]
        }
    }


class BookCreate(BookBase):
    """Creation payload for a Book."""
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "title": "To Kill a Mockingbird",
                    "author_id": "660f9500-f39c-41d4-a716-446655440001",
                    "genre": "Fiction",
                    "price": "14.99",
                    "available_copies": 3,
                }
            ]
        }
    }


class BookUpdate(BaseModel):
    """Partial update for a Book; supply only fields to change."""
    title: Optional[str] = Field(None, json_schema_extra={"example": "The Great Gatsby (Revised)"})
    author_id: Optional[UUID] = Field(None, json_schema_extra={"example": "550e8400-e29b-41d4-a716-446655440001"})
    genre: Optional[str] = Field(None, json_schema_extra={"example": "Classic Fiction"})
    price: Optional[Decimal] = Field(None, json_schema_extra={"example": "16.99"}, ge=0)
    available_copies: Optional[int] = Field(None, json_schema_extra={"example": 7}, ge=0)

    model_config = {
        "json_schema_extra": {
            "examples": [
                {"title": "The Great Gatsby (Anniversary Edition)", "price": "18.99"},
                {"available_copies": 8},
                {"genre": "Classic Literature"},
            ]
        }
    }


class BookRead(BookBase):
    """Server representation returned to clients."""
    id: UUID = Field(
        default_factory=uuid4,
        description="Server-generated Book ID.",
        json_schema_extra={"example": "99999999-9999-4999-8999-999999999999"},
    )
    created_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Creation timestamp (UTC).",
        json_schema_extra={"example": "2025-01-15T10:20:30Z"},
    )
    updated_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Last update timestamp (UTC).",
        json_schema_extra={"example": "2025-01-16T12:00:00Z"},
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": "99999999-9999-4999-8999-999999999999",
                    "title": "The Great Gatsby",
                    "author_id": "550e8400-e29b-41d4-a716-446655440000",
                    "genre": "Fiction",
                    "price": "15.99",
                    "available_copies": 5,
                    "created_at": "2025-01-15T10:20:30Z",
                    "updated_at": "2025-01-16T12:00:00Z",
                }
            ]
        }
    }

from __future__ import annotations

from typing import Optional, List
from uuid import UUID, uuid4
from datetime import datetime
from pydantic import BaseModel, Field, EmailStr


class AuthorBase(BaseModel):
    first_name: str = Field(
        ...,
        description="Author's first name.",
        json_schema_extra={"example": "Francis"},
    )
    last_name: str = Field(
        ...,
        description="Author's last name.",
        json_schema_extra={"example": "Fitzgerald"},
    )
    email: Optional[EmailStr] = Field(
        None,
        description="Author's contact email address.",
        json_schema_extra={"example": "f.fitzgerald@email.com"},
    )
    nationality: Optional[str] = Field(
        None,
        description="Author's nationality or country of origin.",
        json_schema_extra={"example": "American"},
    )
    genres: List[str] = Field(
        default_factory=list,
        description="List of genres the author is known for writing.",
        json_schema_extra={"example": ["Fiction", "Literary Fiction"]},
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "first_name": "Francis",
                    "last_name": "Fitzgerald",
                    "email": "f.fitzgerald@email.com",
                    "nationality": "American",
                    "genres": ["Fiction", "Literary Fiction"],
                }
            ]
        }
    }


class AuthorCreate(AuthorBase):
    """Creation payload for an Author."""
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "first_name": "Harper",
                    "last_name": "Lee",
                    "email": "h.lee@email.com",
                    "nationality": "American",
                    "genres": ["Fiction", "Southern Gothic"],
                }
            ]
        }
    }


class AuthorUpdate(BaseModel):
    """Partial update for an Author; supply only fields to change."""
    first_name: Optional[str] = Field(None, json_schema_extra={"example": "F. Scott"})
    last_name: Optional[str] = Field(None, json_schema_extra={"example": "Fitzgerald"})
    email: Optional[EmailStr] = Field(None, json_schema_extra={"example": "scott.fitzgerald@email.com"})
    nationality: Optional[str] = Field(None, json_schema_extra={"example": "American"})
    genres: Optional[List[str]] = Field(
        None,
        json_schema_extra={"example": ["Fiction", "Literary Fiction"]}
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {"first_name": "F. Scott", "last_name": "Fitzgerald"},
                {"email": "new.email@example.com"},
                {"genres": ["Fiction", "Literary Fiction"]},
            ]
        }
    }


class AuthorRead(AuthorBase):
    """Server representation returned to clients."""
    id: UUID = Field(
        default_factory=uuid4,
        description="Server-generated Author ID.",
        json_schema_extra={"example": "88888888-8888-4888-8888-888888888888"},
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
                    "id": "88888888-8888-4888-8888-888888888888",
                    "first_name": "Francis",
                    "last_name": "Fitzgerald",
                    "email": "f.fitzgerald@email.com",
                    "nationality": "American",
                    "genres": ["Fiction", "Literary Fiction"],
                    "created_at": "2025-01-15T10:20:30Z",
                    "updated_at": "2025-01-16T12:00:00Z",
                }
            ]
        }
    }

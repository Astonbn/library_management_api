from pydantic import BaseModel, Field
from typing import Optional
from uuid import UUID, uuid4

# Pydantic models for request/response
class BookBase(BaseModel):
    title: str
    author: str
    isbn: str

class BookCreate(BookBase):
    pass

class BookUpdate(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    isbn: Optional[str] = None

class BookResponse(BookBase):
    id: UUID
    available: bool
    
    class Config:
        from_attributes = True  # For SQLAlchemy compatibility (replaces orm_mode)
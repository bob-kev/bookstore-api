from typing import Optional
from sqlmodel import SQLModel, Field

# Base properties shared across schemas
class BookBase(SQLModel):
    title: str
    author: str
    price: float
    description: Optional[str] = None

# Database Model (Table in Postgres)
class Book(BookBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

# Schema for Creating a Book (No ID required in POST request)
class BookCreate(BookBase):
    pass

# Schema for Reading a Book (Guarantees ID is returned in response)
class BookRead(BookBase):
    id: int

# Schema for Updating a Book (All fields optional)
class BookUpdate(SQLModel):
    title: Optional[str] = None
    author: Optional[str] = None
    price: Optional[float] = None
    description: Optional[str] = None
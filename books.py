from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Sessionuv
from database import get_db, DBBook
from models import BookCreate, BookUpdate, BookResponse
from uuid import UUID

router = APIRouter()

# 1. List all books
@router.get("/", response_model=list[BookResponse])
def list_books(db: Session = Depends(get_db)):
    return db.query(DBBook).all()

# 2. Get book by ID
@router.get("/{book_id}", response_model=BookResponse)
def get_book(book_id: str, db: Session = Depends(get_db)):
    book = db.query(DBBook).filter(DBBook.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

# 3. Add a new book
@router.post("/", response_model=BookResponse, status_code=status.HTTP_201_CREATED)
def add_book(book_data: BookCreate, db: Session = Depends(get_db)):
    # Check if ISBN already exists
    existing_book = db.query(DBBook).filter(DBBook.isbn == book_data.isbn).first()
    if existing_book:
        raise HTTPException(status_code=400, detail="ISBN already exists")
    
    # Create new book
    db_book = DBBook(
        title=book_data.title,
        author=book_data.author,
        isbn=book_data.isbn
    )
    
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book

# 4. Update book details
@router.put("/{book_id}", response_model=BookResponse)
def update_book(book_id: str, book_data: BookUpdate, db: Session = Depends(get_db)):
    book = db.query(DBBook).filter(DBBook.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    
    # Update fields if provided
    update_data = book_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        if value is not None:
            setattr(book, field, value)
    
    db.commit()
    db.refresh(book)
    return book

# 5. Delete a book
@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id: str, db: Session = Depends(get_db)):
    book = db.query(DBBook).filter(DBBook.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    
    db.delete(book)
    db.commit()

# 6. Borrow a book
@router.patch("/{book_id}/borrow", response_model=BookResponse)
def borrow_book(book_id: str, db: Session = Depends(get_db)):
    book = db.query(DBBook).filter(DBBook.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    
    if not book.available:
        raise HTTPException(status_code=409, detail="Book already borrowed")
    
    book.available = False
    db.commit()
    db.refresh(book)
    return book

# 7. Return a book
@router.patch("/{book_id}/return", response_model=BookResponse)
def return_book(book_id: str, db: Session = Depends(get_db)):
    book = db.query(DBBook).filter(DBBook.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    
    book.available = True
    db.commit()
    db.refresh(book)
    return book
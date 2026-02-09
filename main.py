from fastapi import FastAPI
from database import create_tables
from routers import books

# Create tables on startup
create_tables()

app = FastAPI(
    title="Library Management API",
    version="1.0.0",
    description="A REST API for managing books in a library"
)

app.include_router(books.router, prefix="/books", tags=["Books"])

@app.get("/")
def root():
    return {"message": "Library Management API is running"}
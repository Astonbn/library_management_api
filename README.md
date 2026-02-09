# Library Management API

A RESTful API for managing books in a library system, built with FastAPI.

## Features

-  CRUD operations for books
- Borrow and return books with validation
- Proper HTTP status codes and error handling
-  Request validation using Pydantic models
-  In-memory data storage (extendable to database)
-  Automatic API documentation (Swagger UI & ReDoc)

## Technology Stack

- *Python 3.9
- *FastAPI* - Modern web framework
- *Pydantic* - Data validation
- *Uvicorn* - ASGI server
- *UUID - Unique identifier generation

## Installation

### 1. Clone the repository
```bash
git clone https://github.com/Astonbn/library-management-api.git
cd library-management-api
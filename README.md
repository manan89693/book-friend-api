# 📚 Book Friend API

**Book Friend API** is a FastAPI-based backend service that provides book data, recommendations, and related metadata through a clean, modular architecture.  
It is designed to serve as the backend for the **Book Friend** application, supporting features such as book listings, recommendation retrieval, and structured data responses.

---

## 🚀 Features

- **Books API** – Retrieve all books, single book details, and filter results.
- **Recommendation Engine** – Get book recommendations based on a given book ID.
- **Health & Status Endpoints** – Check service liveness and readiness.
- **Structured Validation** – Uses **Pydantic** schemas for request and response validation.
- **Database Integration** – Built with **SQLAlchemy ORM** for PostgreSQL or other supported relational databases.
- **Modular Design** – Clear separation of concerns: API, core config, and database models.
- **Error Handling** – Unified error response schemas.

---

## 🗂 Project Structure

```plaintext
book-friend-api/
├── pyproject.toml           # Project metadata and dependencies
├── requirements.txt         # Dependency list
└── src/
    ├── api/
    │   ├── routers/
    │   │   ├── __init__.py
    │   │   ├── books.py              # /library/books endpoints
    │   │   ├── home.py               # /library and /library/health endpoints
    │   │   └── recommendation.py     # /library/recommendation endpoints
    │   └── schemas/
    │       ├── __init__.py
    │       ├── book.py
    │       ├── error.py
    │       └── rec.py
    │
    ├── core/
    │   ├── __init__.py
    │   ├── config.py
    │   ├── errors.py
    │   └── middleware.py
    │
    ├── db/
    │   ├── models/
    │   │   ├── __init__.py
    │   │   ├── book.py
    │   │   ├── book_rec.py
    │   │   ├── genre.py
    │   │   ├── media_type.py
    │   │   ├── rating.py
    │   │   └── user.py
    │   ├── __init__.py
    │   ├── base.py
    │   └── session.py
    │
    ├── __init__.py
    └── main.py
```

---

## ⚙️ Technology Stack

- **Framework**: [FastAPI](https://fastapi.tiangolo.com/)
- **Validation**: [Pydantic](https://docs.pydantic.dev/)
- **Database ORM**: [SQLAlchemy](https://www.sqlalchemy.org/)
- **Database**: PostgreSQL (configurable)
- **Environment Management**: `.env` for configuration
- **Middleware**: Custom request/response middleware support

---

## 📦 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/manan89693/book-friend-api.git
   cd book-friend-api
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate   # Linux/macOS
   .venv\Scripts\activate      # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```env
   # App settings
    ENV=dev
    APP_NAME='BookFriend API'
    DEBUG=True
    
    # Database settings
    POSTGRES_HOST=localhost
    POSTGRES_PORT=5432
    POSTGRES_USER=<user>
    POSTGRES_PASSWORD=<password>
    POSTGRES_DB=<database>
   ```

---

## ▶️ Running the API

- Run:
    ```bash
    uvicorn src.main:app --reload
    ```

- **Base URL**: `http://127.0.0.1:8000`
- **Swagger UI**: `http://127.0.0.1:8000/docs`
- **ReDoc**: `http://127.0.0.1:8000/redoc`

---

## 📌 API Endpoints

### **Home**
| Method | Endpoint                     | Description       |
|--------|------------------------------|-------------------|
| GET    | `/library/`                   | Homepage          |
| GET    | `/library/health/live`        | Liveness check    |
| GET    | `/library/health/ready`       | Readiness check   |

#### Example Response
```json
{
  "message": "Welcome to the Book Friend API",
  "status": "running"
}
```

---

### **Books**
| Method | Endpoint                      | Description                 |
|--------|-------------------------------|-----------------------------|
| GET    | `/library/books/`              | List books (with filters)   |
| GET    | `/library/books/{book_id}`     | Get details of a book       |

#### Query Parameters for `/library/books/`:
- `limit` *(integer)* – Number of books to return (default: 20)
- `offset` *(integer)* – Skip a number of results (default: 0)
- `q` *(string)* – Search in title or author
- `min_rating` *(float)* – Minimum rating
- `sort` *(string)* – Comma-separated sort fields (default: `"title,asc"`)

#### Schemas

**BookBrief**
```json
{
  "id": "uuid",
  "title": "string",
  "author": "string|null",
  "image_url": "string|null",
  "rating": "number|null"
}
```

**BookCard**
```json
{
  "id": "uuid",
  "title": "string",
  "author": "string|null",
  "image_url": "string|null",
  "rating": "number|null",
  "year": "integer|null"
}
```

**BookOut**
```json
{
  "id": "uuid",
  "title": "string",
  "author": "string|null",
  "year": "integer|null",
  "description": "string|null",
  "image_url": "string|null",
  "reviews_count": "integer|null",
  "rating": "number|null",
  "featured_rating": "number|null",
  "sentiment_score": "number|null",
  "summary": "string|null"
}
```

#### Example Response – List Books
```json
[
  {
    "id": "4679ecc9-6279-4699-b1ce-52cba000cf09",
    "title": "string",
    "author": "string",
    "image_url": "string",
    "rating": 4.5
  }
]
```

#### Example Response – Get Book Details
```json
{
  "id": "4679ecc9-6279-4699-b1ce-52cba000cf09",
  "title": "string",
  "author": "string",
  "year": 2021,
  "description": "string",
  "image_url": "string",
  "reviews_count": 100,
  "rating": 4.5,
  "featured_rating": 4.7,
  "sentiment_score": 0.92,
  "summary": "string"
}
```

---

### **Recommendation**
| Method | Endpoint                                  | Description                          |
|--------|-------------------------------------------|--------------------------------------|
| GET    | `/library/recommendation/{book_id}`       | Get recommendations for a book      |

#### Schema – BookRecItem
```json
{
  "base_book_id": "uuid",
  "rec_book": {
    "id": "uuid",
    "title": "string",
    "author": "string|null",
    "image_url": "string|null",
    "rating": "number|null",
    "year": "integer|null"
  },
  "rank": "integer",
  "score": "number",
  "reason": "string|null"
}
```

#### Example Response
```json
{
  "base_book_id": "762a1fb2-9f11-4e42-980d-c7e9b803b8aa",
  "rec_book": {
    "id": "123e4567-e89b-12d3-a456-426614174000",
    "title": "Example Book",
    "author": "Author Name",
    "image_url": "https://example.com/image.jpg",
    "rating": 4.3,
    "year": 2020
  },
  "rank": 1,
  "score": 0.95,
  "reason": "Similar genre and high ratings"
}
```

---

## 🗄 Database Models

- **Book** – Core book details
- **BookRec** – Recommendation mapping
- **Genre** – Genre classification
- **MediaType** – Book format (e.g., ebook, hardcover)
- **Rating** – Ratings from users or sources
- **User** – User profile data

---

## 📄 License

This project is for academic purposes only.
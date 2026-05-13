import contextlib

from fastapi import FastAPI
from src.books.routes import book_router
from src.auth.routes import auth_router
from src.tags.routes import tags_router
from src.reviews.routes import review_router
from src.db.main import init_db
from contextlib import asynccontextmanager
from .errors import register_all_errors
from .middleware import register_middleware

@asynccontextmanager
async def life_span(app: FastAPI):
    print("server is starting")
    from src.db.models import Book
    await init_db()
    yield
    print("server has been stopped")


version_prefix="v1"

app = FastAPI(
    title="Bookly",
    description="A FAST api for a book review service",
    version=version_prefix,
    docs_url=f"/api/{version_prefix}/docs",
    redoc_url=f"/api/{version_prefix}/redoc",
    contact={
        "email": "sajjad.athar@gmail.com"
    }
)
register_all_errors(app)
register_middleware(app)

app.include_router(book_router, prefix=f"/api/{version_prefix}/books", tags=['books'])
app.include_router(auth_router, prefix=f"/api/{version_prefix}/auth", tags=['auth'])
app.include_router(review_router, prefix=f"/api/{version_prefix}/reviews", tags=['reviews'])
app.include_router(tags_router, prefix=f"/{version_prefix}/tags", tags=["tags"])















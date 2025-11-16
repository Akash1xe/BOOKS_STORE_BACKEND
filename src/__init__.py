from fastapi import FastAPI
from src.books.routes import books_router

from contextlib import asynccontextmanager  

from src.db.main import init_db

@asynccontextmanager  # this will help us to manage the lifespan of the application
async def life_span(app: FastAPI):
    print(f"server is starting up...")  # this will print when the server starts
    await init_db()  # this data base connection function will run and then the database get connect 
    yield   # this is seperating the startup and shutdown events
    print(f"server is shutting down...")  #now we pass this to the app=FASTAPI()




version="v1"

app = FastAPI(
    title="Bookly API",
    description="An API for managing books",
    version=version,
    lifespan=life_span
)

app.include_router(books_router, prefix=f"/api/{version}/books", tags=["books"])
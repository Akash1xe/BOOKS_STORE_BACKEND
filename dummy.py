"""


from fastapi import FastAPI, Header
from typing import Dict,Optional
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
async def read_root():
    return {"Hello": "World"}


@app.get("/greet/{name}") # this name is a path parameter and passed to the function and see in the response
async def greet_name(name: str) -> dict:
    return {"message": f"Hello, {name}!"}

class BOOKCreateModel(BaseModel):
    title: str
    author: Optional[str] = None


@app.post("/CreateBook")
async def create_book(book: BOOKCreateModel):
    return {"title": book.title, "author": book.author}


@app.get("/get_headers")
async def get_headers(
    accept:str=Header(None),
    user_agent:Optional[str]=Header(None),
    content_type:Optional[str]=Header(None),
    host:Optional[str]=Header(None)
):
    
    request_headers = {}

    request_headers["accept"] = accept
    request_headers["user_agent"] = user_agent
    request_headers["content_type"] = content_type
    request_headers["host"] = host
    return request_headers


"""
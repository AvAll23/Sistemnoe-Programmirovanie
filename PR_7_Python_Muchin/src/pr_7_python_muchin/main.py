import uvicorn
import json
from pydantic import BaseModel
from fastapi import FastAPI

app = FastAPI(
    title="FastAPIPractice",
    description="First FastAPI application",
    docs_url="/docs",
    redoc_url="/redoc"
)

with open("src/pr_7_python_muchin/data.json", "r", encoding="cp1251") as f:
    data = json.load(f)

class Book(BaseModel):
    id: int
    title: str
    author: str
    year: int
    genre: str
    price: float
    in_stock: bool

@app.get("/books", response_model=list[Book])
async def get_books():
    return data["books"]

@app.get("/books/{book_id}", response_model=Book)
async def get_book(book_id: int):
    for book in data["books"]:
        if book["id"] == book_id:
            return book
    return None

# zadanie 2
@app.post("/books", response_model=Book)
async def add_book(book: Book):
    data["books"].append(book.dict())

    with open("src/pr_7_python_muchin/data.json", "w", encoding="cp1251") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

    return book

# zadanie 3
@app.delete("/books/{book_id}")
async def delete_book(book_id: int):
    for book in data["books"]:
        if book["id"] == book_id:
            data["books"].remove(book)

            with open("src/pr_7_python_muchin/data.json", "w", encoding="cp1251") as f:
                json.dump(data, f, ensure_ascii=False, indent=4)

            return {"message": "Book deleted successfully"}

    return {"message": "Book not found"}

# zadanie 4
@app.put("/books/{book_id}", response_model=Book)
async def update_book(book_id: int, updated_book: Book):
    for index, book in enumerate(data["books"]):
        if book["id"] == book_id:
            data["books"][index] = updated_book.dict()

            with open("src/pr_7_python_muchin/data.json", "w", encoding="cp1251") as f:
                json.dump(data, f, ensure_ascii=False, indent=4)

            return updated_book

    return None

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
from fastapi import FastAPI, Path, Query, HTTPException
from models.Book import Book, BookRequest
from starlette import status

BOOKS = [
    Book(1, 'Title One', 'Author One', "Description 1", 1, 2025),
    Book(2, 'Title Two', 'Author Two', "Description 2", 3, 2026),
    Book(3, 'Title Three', 'Author One', "Description 3", 3, 2024),
    Book(4, 'Title Four', 'Author Two', "Description 4", 4, 2025),
    Book(5, 'Title Five', 'Author Three', "Description 5", 5, 2024),
]

app = FastAPI()


@app.get("/")
def index():
    return {"Hello": "World"}


@app.get("/books", status_code=status.HTTP_200_OK)
async def read_all_books():
    return BOOKS


@app.get("/books/rating", status_code=status.HTTP_200_OK)
async def get_books_by_rating(rating: int = Query(gt=0, lt=6)):
    searched_books = [book for book in BOOKS if book.rating == rating]
    if len(searched_books) == 0:
        raise HTTPException(status_code=404, detail="Items not found")
    return searched_books


@app.get("/books/author", status_code=status.HTTP_200_OK)
async def get_books_by_author(author: str = Query(min_length=3, max_length=50)):
    searched_books = [book for book in BOOKS if book.author.casefold() == author.casefold()]
    if len(searched_books) == 0:
        raise HTTPException(status_code=404, detail="Items not found")
    return searched_books


@app.get("/books/published_date", status_code=status.HTTP_200_OK)
async def get_books_by_published_date(published_date: int = Query(gt=1990, lt=2050)):
    searched_books = [book for book in BOOKS if book.published_date == published_date]
    if len(searched_books) == 0:
        raise HTTPException(status_code=404, detail="Items not found")
    return searched_books


@app.get("/books/{book_id}", status_code=status.HTTP_200_OK)
async def get_book_by_id(book_id: int = Path(gt=0)):
    try:
        searched_book = [book for book in BOOKS if book.id == book_id][0]
        return searched_book
    except IndexError:
        raise HTTPException(status_code=404, detail="Item not found")


@app.get("/books/title/{book_title}", status_code=status.HTTP_200_OK)
async def read_book_by_title(book_title: str = Path(min_length=3, max_length=50)):
    searched_book = [book for book in BOOKS if book.title.casefold() == book_title.casefold()]
    if len(searched_book) == 0:
        raise HTTPException(status_code=404, detail="Item not found")
    return searched_book


@app.get("/books/{author}/{rating}", status_code=status.HTTP_200_OK)
async def get_book_by_author_and_category(author: str = Path(min_length=3, max_length=50),
                                          rating: int = Path(gt=0, lt=6)):
    searched_books = []
    for book in BOOKS:
        if (book.author.casefold() == author.casefold() and
                book.rating == rating):
            searched_books.append(book)
    if len(searched_books) == 0:
        raise HTTPException(status_code=404, detail="Items not found")
    return searched_books


@app.post("/books/create_book", status_code=status.HTTP_201_CREATED)
async def create_book(book_request: BookRequest):
    new_book = Book(**book_request.model_dump())
    book_to_add = generate_id(new_book)
    BOOKS.append(book_to_add)
    return {"message": f"{book_to_add.title} created successfully!"}


@app.put("/books/update_book/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def update_book(book_request: BookRequest, book_id: int = Path(gt=0)):
    book_to_update = [book for book in BOOKS if book.id == book_id][0]
    updated_book_body = Book(**book_request.model_dump())
    book_to_update.title = updated_book_body.title
    book_to_update.author = updated_book_body.author
    book_to_update.description = updated_book_body.description
    book_to_update.rating = updated_book_body.rating
    book_to_update.published_date = updated_book_body.published_date
    return {"message": f"{book_to_update.title} updated successfully!"}


@app.delete("/books/delete_book/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_id: int = Path(gt=0)):
    book_to_delete = [book for book in BOOKS if book.id == book_id][0]
    BOOKS.remove(book_to_delete)
    return {"message": f"{book_to_delete.title} deleted successfully!"}


def generate_id(book):
    new_id = 1 if len(BOOKS) == 0 else BOOKS[-1].id + 1
    book.id = new_id
    return book

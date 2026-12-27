from fastapi import FastAPI, Body
from models.Book import Book, BookRequest

BOOKS = [
    Book(1, 'Title One', 'Author One', "Description 1", 1),
    Book(2, 'Title Two', 'Author Two', "Description 2", 2),
    Book(3, 'Title Three', 'Author One', "Description 3", 3),
    Book(4, 'Title Four', 'Author Two', "Description 4", 4),
    Book(5, 'Title Five', 'Author Three', "Description 5", 5),
]

app = FastAPI()


@app.get("/")
def index():
    return {"Hello": "World"}


@app.get("/books")
async def read_all_books():
    return BOOKS


@app.get("/books/categories")
async def get_books_by_category(category: str):
    searched_books = [book for book in BOOKS if book.get("category").casefold() == category.casefold()]
    return searched_books


@app.get("/books/author")
async def get_books_by_author(author: str):
    books = [book for book in BOOKS if book.get("author").casefold() == author.casefold()]
    return books


@app.get("/books/{book_title}")
async def read_book(book_title: str):
    print("By Title")
    searched_book = [book for book in BOOKS if book['title'].casefold() == book_title.casefold()]
    return searched_book


@app.get("/books/{author}/{category}")
async def get_book_by_author_and_category(author: str, category: str):
    books = []
    for book in BOOKS:
        if (book.get('author').casefold() == author.casefold() and
                book.get('category').casefold() == category.casefold()):
            books.append(book)
    return books


@app.post("/books/create_book")
async def create_book(book_request: BookRequest):
    new_book = Book(**book_request.model_dump())
    book_to_add = generate_id(new_book)
    BOOKS.append(book_to_add)
    return {"message": f"{book_to_add.title} created successfully!"}


@app.put("/books/update_book/{book_title}")
async def update_book(book_title: str, updated_book=Body()):
    book_to_update = [book for book in BOOKS if book.get("title").casefold() == book_title.casefold()][0]
    book_to_update['title'] = updated_book.get('title')
    book_to_update['author'] = updated_book.get('author')
    book_to_update['category'] = updated_book.get('category')
    return {"message": f"{book_to_update.get('title')} updated successfully!"}


@app.delete("/books/delete_book/{book_title}")
async def delete_book(book_title: str):
    book_to_delete = [book for book in BOOKS if book.get("title").casefold() == book_title.casefold()][0]
    BOOKS.remove(book_to_delete)
    return {"message": "Book deleted successfully!"}


def generate_id(book):
    id = 1 if len(BOOKS) == 0 else BOOKS[-1].id + 1
    book.id = id
    return book
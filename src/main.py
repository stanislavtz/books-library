from fastapi import FastAPI, Body

BOOKS = [
    {'title': 'Title One', 'author': 'Author One', 'category': 'science'},
    {'title': 'Title Two', 'author': 'Author Two', 'category': 'science'},
    {'title': 'Title Three', 'author': 'Author Three', 'category': 'history'},
    {'title': 'Title Four', 'author': 'Author Four', 'category': 'math'},
    {'title': 'Title Five', 'author': 'Author Five', 'category': 'math'},
    {'title': 'Title Six', 'author': 'Author Two', 'category': 'math'}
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
async def create_book(new_book=Body()):
    BOOKS.append(new_book)
    return {"message": f"{new_book.get('title')} created successfully!"}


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



def borrow_book(book, user):
    book.borrowed_by = user
    book.save()
    return book
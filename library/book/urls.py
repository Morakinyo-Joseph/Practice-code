from django.urls import path
from .views import CreateBookView, RetrieveBookView, BorrowBookView

urlpatterns = [
    path("create", CreateBookView.as_view(), name="book-create"),
    path("get", RetrieveBookView.as_view(), name="book-retrieve"),
    path("borrow/<str:book_id>", BorrowBookView.as_view(), name="book-borrow"),
]
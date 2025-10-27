from django.urls import path
from .views import BookListView, ReserveBookView, ReservedBooksView,ReturnBookView

urlpatterns = [
    path('books/', BookListView.as_view(), name='book-list'),
    path('reserve/<int:book_id>/', ReserveBookView.as_view(), name='reserve-book'),
    path('reservations/', ReservedBooksView.as_view(), name='reserved-books'),
    path("return/<int:book_id>/", ReturnBookView.as_view(), name="return-book"),

]

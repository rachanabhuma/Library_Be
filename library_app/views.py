from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.utils import timezone
from .models import Book
from .serializers import BookSerializer

# 1️⃣ Get all books
class BookListView(APIView):
    def get(self, request):
        books = Book.objects.all()
        serializer = BookSerializer(books, many=True)
        return Response(serializer.data)

# 2️⃣ Reserve a book
class ReserveBookView(APIView):
    def post(self, request, book_id):
        try:
            book = Book.objects.get(id=book_id)
        except Book.DoesNotExist:
            return Response({"error": "Book not found"}, status=status.HTTP_404_NOT_FOUND)
        
        if book.is_booked:
            return Response({"error": "Book already reserved"}, status=status.HTTP_400_BAD_REQUEST)
        
        book.is_booked = True
        book.booked_date = timezone.now()
        book.save()
        
        return Response({"message": f"'{book.title}' reserved successfully!"}, status=status.HTTP_200_OK)

# 3️⃣ View all reserved books
class ReservedBooksView(APIView):
    def get(self, request):
        reserved = Book.objects.filter(is_booked=True)
        serializer = BookSerializer(reserved, many=True)
        return Response(serializer.data)

# 4️⃣ Return a book
class ReturnBookView(APIView):
    def post(self, request, book_id):
        try:
            book = Book.objects.get(id=book_id)
        except Book.DoesNotExist:
            return Response({"error": "Book not found"}, status=status.HTTP_404_NOT_FOUND)

        if not book.is_booked:
            return Response({"error": "Book is not reserved"}, status=status.HTTP_400_BAD_REQUEST)

        # Return the book
        book.is_booked = False
        book.booked_date = None
        book.save()

        return Response({"message": f"'{book.title}' returned successfully!"}, status=status.HTTP_200_OK)

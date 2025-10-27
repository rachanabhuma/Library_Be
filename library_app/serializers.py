# serializers.py
from rest_framework import serializers
from .models import Book, Reservation

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'

class ReservationSerializer(serializers.ModelSerializer):
    book_id = serializers.IntegerField(write_only=True)  # ID of the book to reserve

    class Meta:
        model = Reservation
        fields = ['book_id', 'name', 'roll', 'email', 'branch']

    def create(self, validated_data):
        book_id = validated_data.pop('book_id')
        book = Book.objects.get(id=book_id)
        reservation = Reservation.objects.create(book=book, **validated_data)
        book.is_booked = True
        book.save()
        return reservation

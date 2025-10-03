import logging
from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Book


log = logging.getLogger(__name__)


class BookSerializer(serializers.ModelSerializer):
    title = serializers.CharField(
        required=False
    )
    author = serializers.CharField(
        required=False
    )
    year = serializers.CharField(
        required=False
    )
    class Meta:
        model = Book
        fields = ("title", "author", "year", "created_at")
        read_only_fields = ("id", "created_at")

    def create(self, validated_data):
        book_instance = Book.objects.create(**validated_data)
        log.info(f"Book Creation: {book_instance.id} created.")
        return book_instance
    
    def update(self, instance, validated_data):
        user = self.context.get("user")
        super().update(instance, validated_data)
        instance.borrowed_by = user
        instance.borrowed = True
        instance.save()
        return validated_data


class BookFilterSerializer(serializers.Serializer):
    book_id = serializers.PrimaryKeyRelatedField(
        queryset = Book.objects.all(),
        required=False
    )
    title = serializers.CharField(
        required=False
    )
    user = serializers.PrimaryKeyRelatedField(
        queryset = User.objects.all(),
        required=False
    )

    def validate(self, attrs):
        book_id = attrs.get("book_id")
        user = attrs.get("user")

        if book_id:
            attrs["book_id"] = book_id.id
        
        if user:
            attrs["user"] = user.id

        

        return attrs
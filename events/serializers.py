from rest_framework import serializers
from .models import Category, Organizer, Attendee, Event


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "slug"]


class OrganizerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Organizer
        fields = ["id", "name", "email"]


class AttendeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Attendee
        fields = ["id", "name", "email"]


class EventSerializer(serializers.ModelSerializer):
    category_details = CategorySerializer(source="category", read_only=True)
    organizer_details = OrganizerSerializer(source="organizer", read_only=True)
    attendee_details = AttendeeSerializer(source="attendees", many=True, read_only=True)

    class Meta:
        model = Event
        fields = ["id", "title", "category", "organizer", "attendees", "price",
                  "max_capacity", "starts_at", "is_active", "category_details",
                  "organizer_details", "attendee_details"]

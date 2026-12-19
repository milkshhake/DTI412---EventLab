from rest_framework import viewsets
from .models import Category, Organizer, Attendee, Event
from .serializers import CategorySerializer, OrganizerSerializer, AttendeeSerializer, EventSerializer


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all().order_by("id")
    serializer_class = CategorySerializer


class OrganizerViewSet(viewsets.ModelViewSet):
    queryset = Organizer.objects.all().order_by("id")
    serializer_class = OrganizerSerializer


class AttendeeViewSet(viewsets.ModelViewSet):
    queryset = Attendee.objects.all().order_by("id")
    serializer_class = AttendeeSerializer


class EventViewSet(viewsets.ModelViewSet):
    serializer_class = EventSerializer

    def get_queryset(self):
        qs = Event.objects.select_related("category", "organizer").prefetch_related("attendees").order_by("id")
        params = self.request.query_params
        if params.get("active") == "true":
            qs = qs.active()
        if params.get("affordable_or_web") == "true":
            qs = qs.affordable_or_web()
        if params.get("over_capacity") == "true":
            qs = qs.over_capacity()
        if params.get("category"):
            qs = qs.filter(category__slug=params["category"])
        return qs

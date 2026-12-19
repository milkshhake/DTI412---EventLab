from decimal import Decimal
from django.test import TestCase
from django.utils import timezone
from rest_framework.test import APIClient
from .models import Category, Organizer, Attendee, Event


class EventTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.category = Category.objects.create(name="Web Development", slug="web-dev")
        self.organizer = Organizer.objects.create(name="Sam", email="sam@example.com")
        self.attendee = Attendee.objects.create(name="Alex", email="alex@example.com")
        self.data = {"title": "Web Summit", "category": self.category.pk,
                     "organizer": self.organizer.pk, "attendees": [self.attendee.pk],
                     "price": "45.00", "max_capacity": 1,
                     "starts_at": timezone.now().isoformat(), "is_active": True}

    def test_crud(self):
        response = self.client.post("/api/events/", self.data, format="json")
        self.assertEqual(response.status_code, 201)
        url = f"/api/events/{response.data['id']}/"
        self.assertEqual(self.client.get(url).status_code, 200)
        self.assertEqual(self.client.patch(url, {"title": "Updated"}, format="json").status_code, 200)
        self.assertEqual(self.client.delete(url).status_code, 204)
        self.assertEqual(self.client.get(url).status_code, 404)

    def test_invalid(self):
        self.assertEqual(self.client.post("/api/events/", {}, format="json").status_code, 400)

    def test_filters(self):
        event = Event.objects.create(title="Web", category=self.category, organizer=self.organizer,
                                     price=Decimal("60"), max_capacity=0, starts_at=timezone.now())
        event.attendees.add(self.attendee)
        self.assertEqual(list(Event.objects.affordable_or_web()), [event])
        self.assertEqual(list(Event.objects.over_capacity()), [event])
        self.assertEqual(len(self.client.get("/api/events/?over_capacity=true").data), 1)

    def test_active_query_count(self):
        Event.objects.create(title="Web", category=self.category, organizer=self.organizer,
                             price=Decimal("10"), max_capacity=10, starts_at=timezone.now())
        with self.assertNumQueries(2):
            for event in Event.objects.active():
                _ = event.category.name, event.organizer.name, list(event.attendees.all())

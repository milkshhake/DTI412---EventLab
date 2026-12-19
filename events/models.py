from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name


class Organizer(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField()

    def __str__(self):
        return self.name


class Attendee(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.name


class EventQuerySet(models.QuerySet):
    def active(self):
        return self.filter(is_active=True).select_related("category", "organizer").prefetch_related("attendees")

    def affordable_or_web(self):
        from django.db.models import Q
        return self.filter(Q(price__lt=50) | Q(category__slug="web-dev"))

    def over_capacity(self):
        from django.db.models import Count, F
        return self.annotate(attendee_count=Count("attendees")).filter(attendee_count__gt=F("max_capacity"))


class Event(models.Model):
    title = models.CharField(max_length=200)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="events")
    organizer = models.ForeignKey(Organizer, on_delete=models.PROTECT, related_name="events")
    attendees = models.ManyToManyField(Attendee, blank=True, related_name="events")
    price = models.DecimalField(max_digits=10, decimal_places=2)
    max_capacity = models.PositiveIntegerField()
    starts_at = models.DateTimeField()
    is_active = models.BooleanField(default=True)

    objects = EventQuerySet.as_manager()

    def __str__(self):
        return self.title

from django.db import models
from clients.models import Client
from venues.models import Venue
from suppliers.models import Supplier
from datetime import datetime
from universities.models import University



class Event(models.Model):

    class Status(models.TextChoices):
        PLANNING = "Planning", "Planning"
        OPEN = "Open", "Open"
        RECRUITING = "Recruiting", "Recruiting"
        READY = "Ready", "Ready"
        RUNNING = "Running", "Running"
        FINISHED = "Finished", "Finished"
        CANCELLED = "Cancelled", "Cancelled"

    title = models.CharField(
        max_length=200
    )

    client = models.ForeignKey(
        Client,
        on_delete=models.CASCADE,
        related_name="events"
    )

    venue = models.ForeignKey(
        Venue,
        on_delete=models.CASCADE,
        related_name="events"
    )

    suppliers = models.ManyToManyField(
        Supplier,
        blank=True,
        related_name="events"
    )

    start_date = models.DateField()

    end_date = models.DateField()

    start_time = models.TimeField()

    end_time = models.TimeField()

    needed_workers = models.PositiveIntegerField()

    salary_per_worker = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    budget = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    description = models.TextField(
        blank=True
    )

    notes = models.TextField(
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PLANNING
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    image = models.ImageField(
    upload_to="events/",
    blank=True,
    null=True
    )

    logo = models.FileField(
        upload_to="events/logos/",
        blank=True,
        null=True
    )

    ticket_banner = models.ImageField(
    upload_to="tickets/banners/",
    blank=True,
    null=True
    )

    application_deadline = models.DateTimeField()

    code = models.CharField(
    max_length=30,
    unique=True,
    blank=True,
    editable=False
    )
    ticket_prefix = models.CharField(
        max_length=10,
        help_text="Example: CS, AI, JF"
    )

    class Meta:
        ordering = ["-start_date"]

    def save(self, *args, **kwargs):

        if not self.code:

            year = datetime.now().year

            last_event = (
                Event.objects.filter(code__startswith=f"EV-{year}")
                .order_by("-id")
                .first()
            )

            if last_event:
                last_number = int(last_event.code.split("-")[-1])
                new_number = last_number + 1
            else:
                new_number = 1

            self.code = f"EV-{year}-{new_number:04d}"

        super().save(*args, **kwargs)

    def __str__(self):
        return self.title
    

class EventRequirement(models.Model):

    class ParticipantType(models.TextChoices):
        STUDENT = "Student", "Student"
        GRADUATE = "Graduate", "Graduate"


    class Gender(models.TextChoices):
        MALE = "Male", "Male"
        FEMALE = "Female", "Female"


    class AcademicYear(models.TextChoices):
        FIRST = "First", "First"
        SECOND = "Second", "Second"
        THIRD = "Third", "Third"
        FOURTH = "Fourth", "Fourth"
        FIFTH = "Fifth", "Fifth"
        GRADUATE = "Graduate", "Graduate"

    class Operator(models.TextChoices):
        EQUAL = "=", "="
        NOT_EQUAL = "!=", "!="
        GREATER_THAN = ">", ">"
        GREATER_EQUAL = ">=", ">="
        LESS_THAN = "<", "<"
        LESS_EQUAL = "<=", "<="
        IN = "IN", "IN"

    class RequirementType(models.TextChoices):
        UNIVERSITY = "University", "University"
        ACADEMIC_YEAR = "Academic Year", "Academic Year"
        PARTICIPANT_TYPE = "Participant Type", "Participant Type"
        GENDER = "Gender", "Gender"
        AGE = "Age", "Age"


    is_active = models.BooleanField(
        default=True
    )

    operator = models.CharField(
        max_length=5,
        choices=Operator.choices,
        default=Operator.EQUAL
    )

    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        related_name="requirements"
    )

    requirement_type = models.CharField(
        max_length=30,
        choices=RequirementType.choices
    )
    university = models.ForeignKey(
        University,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )
    participant_type = models.CharField(
        max_length=20,
        choices=ParticipantType.choices,
        blank=True,
        null=True
    )

    gender = models.CharField(
        max_length=10,
        choices=Gender.choices,
        blank=True,
        null=True
    )

    academic_year = models.CharField(
        max_length=20,
        choices=AcademicYear.choices,
        blank=True,
        null=True
    )

    number_value = models.PositiveIntegerField(
    null=True,
    blank=True,
    help_text="Used for Age"
    
    )
    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ["requirement_type"]

    def __str__(self):
        return f"{self.event.title} - {self.requirement_type}"
    
class EventFormField(models.Model):

    class FieldType(models.TextChoices):
        TEXT = "Text", "Text"
        TEXTAREA = "Textarea", "Textarea"
        NUMBER = "Number", "Number"
        EMAIL = "Email", "Email"
        PHONE = "Phone", "Phone"
        DATE = "Date", "Date"
        FILE = "File", "File"
        SELECT = "Select", "Select"

    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        related_name="form_fields"
    )

    label = models.CharField(
        max_length=200
    )

    field_type = models.CharField(
        max_length=20,
        choices=FieldType.choices
    )

    required = models.BooleanField(
        default=True
    )

    placeholder = models.CharField(
        max_length=200,
        blank=True
    )

    order = models.PositiveIntegerField(
        default=1
    )

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return f"{self.event.title} - {self.label}"
    
class EventFormFieldChoice(models.Model):

    field = models.ForeignKey(
        EventFormField,
        on_delete=models.CASCADE,
        related_name="choices"
    )

    value = models.CharField(
        max_length=100
    )

    order = models.PositiveIntegerField(
        default=1
    )

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.value
# Create your models here.

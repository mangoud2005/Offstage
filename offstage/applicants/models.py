from django.db import models
from datetime import date
from events.models import Event
from accounts.models import CustomUser
from universities.models import University
from events.models import EventFormField



class Applicant(models.Model):

    user = models.OneToOneField(
    CustomUser,
    on_delete=models.CASCADE,
    related_name="applicant_profile"
    )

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

    full_name = models.CharField(max_length=200)

    email = models.EmailField(unique=True)

    phone = models.CharField(max_length=20,unique=True)

    national_id = models.CharField(
        max_length=14,
        blank=True,
        unique=True
    )

    birth_date = models.DateField()


    gender = models.CharField(
        max_length=10,
        choices=Gender.choices
    )

    address = models.CharField(max_length=255)

    university = models.ForeignKey(
        University,
        on_delete=models.PROTECT,
        related_name="applicants"
    )

    faculty = models.CharField(max_length=200)

    academic_year = models.CharField(
        max_length=20,
        choices=AcademicYear.choices
    )


    cv = models.FileField(
        upload_to="applicants/cv/",
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ["full_name"]
    
    @property
    def age(self):
        today = date.today()

        age = today.year - self.birth_date.year

        if (today.month, today.day) < (self.birth_date.month, self.birth_date.day):
            age -= 1

        return age

    def __str__(self):
        return self.user.get_full_name() or self.user.username
    

class  EventRegistration(models.Model):

    applicant = models.ForeignKey(
        Applicant,
        on_delete=models.CASCADE,
        related_name="applications"
    )

    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        related_name="applications"
    )

    applied_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )
    is_eligible = models.BooleanField(
        default=False
    )
    validation_notes = models.TextField(
        blank=True
    )

    class Meta:
        ordering = ["-applied_at"]

        constraints = [
            models.UniqueConstraint(
                fields=["applicant", "event"],
                name="unique_application_per_event",
            )
        ]

    def __str__(self):
        return f"{self.applicant.full_name} → {self.event.title}"
    
class RegistrationAnswer(models.Model):

    registration = models.ForeignKey(
        EventRegistration,
        on_delete=models.CASCADE,
        related_name="answers"
    )

    field = models.ForeignKey(
        EventFormField,
        on_delete=models.CASCADE,
        related_name="answers"
    )

    answer = models.TextField(
        blank=True
    )

    uploaded_file = models.FileField(
        upload_to="registrations/",
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        unique_together = ("registration", "field")

    def __str__(self):
        return f"{self.registration} - {self.field.label}"
# Create your models here.

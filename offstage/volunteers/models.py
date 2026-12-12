from django.db import models
from accounts.models import CustomUser
from events.models import Event
from universities.models import University


class Volunteer(models.Model):

    user = models.OneToOneField(
        CustomUser,
        on_delete=models.CASCADE,
        related_name="volunteer_profile"
    )

    class AcademicYear(models.TextChoices):
        FIRST = "First", "First"
        SECOND = "Second", "Second"
        THIRD = "Third", "Third"
        FOURTH = "Fourth", "Fourth"
        FIFTH = "Fifth", "Fifth"
        GRADUATE = "Graduate", "Graduate"

    full_name = models.CharField(max_length=200)

    email = models.EmailField(unique=True)

    phone = models.CharField(max_length=20, unique=True)

    university = models.ForeignKey(
        University,
        on_delete=models.PROTECT,
        related_name="volunteers"
    )

    faculty = models.CharField(max_length=200)

    academic_year = models.CharField(
        max_length=20,
        choices=AcademicYear.choices
    )

    cv = models.FileField(
        upload_to="volunteers/cv/",
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.full_name


class VolunteerApplication(models.Model):

    class Status(models.TextChoices):
        PENDING = "Pending", "Pending"
        INTERVIEW = "Interview", "Interview"
        APPROVED = "Approved", "Approved"
        REJECTED = "Rejected", "Rejected"
        ORIENTATION = "Orientation", "Orientation"
        ASSIGNED = "Assigned", "Assigned"
        COMPLETED = "Completed", "Completed"

    class PreferredRole(models.TextChoices):
        REGISTRATION = "Registration", "Registration"
        CROWD = "Crowd", "Crowd"
        VIP = "VIP", "VIP"
        SPONSORS = "Sponsors", "Sponsors"
        STAGE = "Stage", "Stage"
        WORKSHOPS = "Workshops", "Workshops"

    volunteer = models.ForeignKey(
        Volunteer,
        on_delete=models.CASCADE,
        related_name="applications"
    )

    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        related_name="volunteer_applications"
    )

    preferred_role_1 = models.CharField(
        max_length=30,
        choices=PreferredRole.choices
    )

    preferred_role_2 = models.CharField(
        max_length=30,
        choices=PreferredRole.choices,
        blank=True
    )

    assigned_role = models.CharField(
        max_length=30,
        choices=PreferredRole.choices,
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING
    )

    interview_date = models.DateTimeField(
        blank=True,
        null=True
    )

    orientation_date = models.DateTimeField(
        blank=True,
        null=True
    )

    interview_notes = models.TextField(
        blank=True
    )

    applied_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ["-applied_at"]

        constraints = [
            models.UniqueConstraint(
                fields=["volunteer", "event"],
                name="unique_volunteer_application"
            )
        ]

    def __str__(self):
        return f"{self.volunteer.full_name} - {self.event.title}"

# Create your models here.

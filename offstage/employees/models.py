from django.db import models
from accounts.models import CustomUser


class Employee(models.Model):

    class Department(models.TextChoices):
        HR = "HR", "HR"
        OPERATIONS = "Operations", "Operations"
        MARKETING = "Marketing", "Marketing"
        FINANCE = "Finance", "Finance"
        IT = "IT", "IT"
        CUSTOMERSERVICE = "Customer Service", "Customer Service"

    user = models.OneToOneField(
        CustomUser,
        on_delete=models.CASCADE,
        related_name="employee_profile"
    )

    employee_id = models.CharField(
        max_length=20,
        unique=True
    )

    department = models.CharField(
        max_length=20,
        choices=Department.choices
    )

    position = models.CharField(
        max_length=100
    )

    hire_date = models.DateField()

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ["employee_id"]

    def __str__(self):
        return f"{self.employee_id} - {self.user.get_full_name() or self.user.username}"

# Create your models here.

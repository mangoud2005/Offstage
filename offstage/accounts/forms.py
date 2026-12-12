from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser


class RegisterForm(UserCreationForm):

    email = forms.EmailField(required=True)

    phone = forms.CharField(
        max_length=20,
        required=True,
        label="Phone Number"
    )

    class Meta:
        model = CustomUser

        fields = [
            "username",
            "email",
            "phone",
            "password1",
            "password2",
        ]
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["username"].widget.attrs.update({
            "placeholder": "Enter your username"
        })

        self.fields["email"].widget.attrs.update({
            "placeholder": "example@email.com"
        })

        self.fields["phone"].widget.attrs.update({
            "placeholder": "01XXXXXXXXX"
        })

        self.fields["password1"].widget.attrs.update({
            "placeholder": "Enter password"
        })

        self.fields["password2"].widget.attrs.update({
            "placeholder": "Confirm password"
        })

        for field in self.fields.values():
            field.widget.attrs["class"] = "form-input"

def clean_username(self):
    username = self.cleaned_data["username"]

    if CustomUser.objects.filter(username=username).exists():
        raise forms.ValidationError("Username already exists.")

    return username


def clean_email(self):
    email = self.cleaned_data["email"]

    if CustomUser.objects.filter(email=email).exists():
        raise forms.ValidationError("Email already exists.")

    return email


def clean_phone(self):
    phone = self.cleaned_data["phone"]

    if CustomUser.objects.filter(phone=phone).exists():
        raise forms.ValidationError("Phone number already exists.")

    return phone
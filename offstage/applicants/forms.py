from django import forms
from .models import Applicant
from django import forms
from events.models import EventFormField


class ApplicantForm(forms.ModelForm):

    class Meta:
        model = Applicant

        fields = [
            "full_name",
            "email",
            "phone",
            "national_id",
            "birth_date",
            "gender",
            "address",
            "university",
            "faculty",
            "academic_year",
            "cv",
        ]



class DynamicRegistrationForm(forms.Form):

    def __init__(self, event, *args, **kwargs):

        super().__init__(*args, **kwargs)

        fields = event.form_fields.all()

        for field in fields:

            if field.field_type == EventFormField.FieldType.TEXT:

                self.fields[f"field_{field.id}"] = forms.CharField(
                    label=field.label,
                    required=field.required
                )

            elif field.field_type == EventFormField.FieldType.TEXTAREA:

                self.fields[f"field_{field.id}"] = forms.CharField(
                    label=field.label,
                    required=field.required,
                    widget=forms.Textarea
                )

            elif field.field_type == EventFormField.FieldType.NUMBER:

                self.fields[f"field_{field.id}"] = forms.IntegerField(
                    label=field.label,
                    required=field.required
                )

            elif field.field_type == EventFormField.FieldType.EMAIL:

                self.fields[f"field_{field.id}"] = forms.EmailField(
                    label=field.label,
                    required=field.required
                )

            elif field.field_type == EventFormField.FieldType.PHONE:

                self.fields[f"field_{field.id}"] = forms.CharField(
                    label=field.label,
                    required=field.required
                )

            elif field.field_type == EventFormField.FieldType.DATE:

                self.fields[f"field_{field.id}"] = forms.DateField(
                    label=field.label,
                    required=field.required,
                    widget=forms.DateInput(attrs={"type": "date"})
                )

            elif field.field_type == EventFormField.FieldType.FILE:

                self.fields[f"field_{field.id}"] = forms.FileField(
                    label=field.label,
                    required=field.required
                )

            elif field.field_type == EventFormField.FieldType.SELECT:

                self.fields[f"field_{field.id}"] = forms.ChoiceField(
                    label=field.label,
                    required=field.required,
                    choices=[
                        (choice.value, choice.value)
                        for choice in field.choices.all()
                    ]
                )
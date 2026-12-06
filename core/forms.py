
from django import forms
from .models import Enquiry


class EnquiryForm(forms.ModelForm):

    class Meta:
        model = Enquiry
        fields = [
            "name",
            "email",
            "phone",
            "service",
            "message",
        ]

        widgets = {
            "name": forms.TextInput(attrs={
                "maxlength": 120,
            }),
            "email": forms.EmailInput(attrs={
                "maxlength": 254,
            }),
            "phone": forms.TextInput(attrs={
                "maxlength": 20,
            }),
            "service": forms.Select(),
            "message": forms.Textarea(attrs={
                "rows": 4,
                "maxlength": 3000,
            }),
        }

    def clean_name(self):
        name = self.cleaned_data["name"].strip()

        if len(name) < 2:
            raise forms.ValidationError(
                "Name must contain at least 2 characters."
            )

        return name

    def clean_message(self):
        message = self.cleaned_data["message"].strip()

        if not message:
            raise forms.ValidationError(
                "Please enter your project details."
            )

        return message

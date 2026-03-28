from django import forms

from .models import Contact


class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ["name", "email", "phone", "notes"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Full name", "autofocus": True}),
            "email": forms.EmailInput(attrs={"placeholder": "email@example.com"}),
            "phone": forms.TextInput(attrs={"placeholder": "+1 555-0100"}),
            "notes": forms.Textarea(attrs={"placeholder": "Notes...", "rows": 4}),
        }

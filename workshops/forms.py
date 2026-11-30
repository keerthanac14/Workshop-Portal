from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Profile

class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)
    profile_image = forms.ImageField(required=False, help_text="JPG, PNG or WEBP; maximum 2 MB.")

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")

    def clean_email(self):
        email = self.cleaned_data["email"]
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("This email is already registered.")
        return email

    def clean_profile_image(self):
        image = self.cleaned_data.get("profile_image")
        validate_image(image)
        return image

def validate_image(image):
    if image:
        ext = image.name.rsplit(".", 1)[-1].lower() if "." in image.name else ""
        if ext not in {"jpg", "jpeg", "png", "webp"}:
            raise forms.ValidationError("Only JPG, JPEG, PNG and WEBP images are allowed.")
        if image.size > 2 * 1024 * 1024:
            raise forms.ValidationError("Image must be 2 MB or smaller.")

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ("image",)

    def clean_image(self):
        image = self.cleaned_data.get("image")
        validate_image(image)
        return image

from django.utils import timezone
from .models import Workshop, WorkshopProposal

class WorkshopForm(forms.ModelForm):
    session_date = forms.DateTimeField(
        input_formats=["%Y-%m-%dT%H:%M"],
        widget=forms.DateTimeInput(attrs={"type":"datetime-local"})
    )
    class Meta:
        model = Workshop
        fields = ("title","speaker_name","session_date","venue","seat_limit","description")
        widgets = {"description": forms.Textarea(attrs={"rows":4})}
    def clean_session_date(self):
        value = self.cleaned_data["session_date"]
        if value <= timezone.now():
            raise forms.ValidationError("Workshop date and time must be in the future.")
        return value
    def clean_seat_limit(self):
        value = self.cleaned_data["seat_limit"]
        if value < 1: raise forms.ValidationError("Seat capacity must be at least 1.")
        return value

class ProposalForm(forms.ModelForm):
    class Meta:
        model = WorkshopProposal
        fields = ("title","speaker_name","proposed_date","description")
        widgets = {"proposed_date": forms.DateInput(attrs={"type":"date"})}
    def clean_proposed_date(self):
        value = self.cleaned_data["proposed_date"]
        if value < timezone.localdate():
            raise forms.ValidationError("Proposal date cannot be in the past.")
        return value

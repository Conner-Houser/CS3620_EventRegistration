from django import forms
from .models import Event


class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = '__all__'
        labels = {
            "firstname": "First Name",
            "lastname": "Last Name",
            "email": "Email Address",
            "phonenumber": "Phone Number",
            "sessions": "Available Sessions",
            "dietary_preferences": "Dietary Preferences",
        }
        error_messages = {
            "firstname" : {
                "required": "Your first name must not be empty",
                "max_length": "Please enter a shorter first name"
            },
            "lastname" : {
                "required": "Your last name must not be empty",
                "max_length": "Please enter a shorter last name"
            },
            "email": {
                "required": "Your email is required!",
                "invalid": "Please enter a valid email address containing '@' ",
                "Unique": "This email has already been used"
            },
            "phonenumber": {
                "required": "Your phone number is required!",
                "max_length": "Your Phone number must be 10 digits",
            },
            "sessions": {
                "required": "You must select one of the available sessions"
            },
            "dietary_preferences": {
                "required": "You must select a dietary preference"
            }
        }

# class EventForm(forms.Form):
#     # Attendee Info
#     firstname = forms.CharField(label="First Name", max_length=100, error_messages={
#         "required": "Your name must not be empty",
#         "max_length": "Please enter a shorter first name"
#     })

#     lastname = forms.CharField(label="Last Name", max_length=100, error_messages={
#         "required": "Your name must not be empty",
#         "max_length": "Please enter a shorter last name"
#     })

#     email = forms.CharField(label="Email", error_messages={
#         "required": "Your email is required!",
#         "invalid": "Please enter a valid email address containing '@' ",
#     })

#     phonenumber = forms.CharField(label="Phone Number", max_length=10, min_length=10, error_messages={
#         "required": "Your phone number is required!",
#         "max_length": "Your Phone number must be 10 digits",
#         "min_length": "Your Phone number must be 10 digits",
#     })

#     # Session Info
#     SESSION_CHOICES = [
#         ('morning', 'Morning Workshop'),
#         ('afternoon', 'Afternoon Seminar'),
#         ('evening', 'Evening Networking Event'),
#     ]

#     sessions = forms.ChoiceField(
#         label="Select Sessions",
#         choices=SESSION_CHOICES,
#         widget=forms.Select,
#         required=True
#         )

#     #Dietary Info
#     DIET_CHOICES = [
#         ('none', 'No Preference'),
#         ('vegetarian', 'Vegetarian'),
#         ('vegan', 'Vegan'),
#         ('gluten_free', 'Gluten-Free'),
#         ('other', 'Other'),
#     ]

#     dietary_preferences = forms.ChoiceField(
#         label="Dietary Preferences",
#         choices=DIET_CHOICES,
#         widget=forms.RadioSelect
#     )

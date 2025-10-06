from django.db import models

# Create your models here.
class Event(models.Model):
    firstname = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phonenumber = models.CharField(max_length=10)
    
    # Session Info
    SESSION_CHOICES = [
        ('morning', 'Morning Workshop'),
        ('afternoon', 'Afternoon Seminar'),
        ('evening', 'Evening Networking Event'),
    ]
    sessions = models.CharField(max_length=20, choices=SESSION_CHOICES)

    # Dietary Info
    DIET_CHOICES = [
        ('none', 'No Preference'),
        ('vegetarian', 'Vegetarian'),
        ('vegan', 'Vegan'),
        ('gluten_free', 'Gluten-Free'),
        ('other', 'Other'),
    ]
    dietary_preferences = models.CharField(max_length=20, choices=DIET_CHOICES)
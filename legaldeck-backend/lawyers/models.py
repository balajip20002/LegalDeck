from django.db import models
from accounts.models import User

class LawyerProfile(models.Model):
    SPECIALIZATION_CHOICES = [
        ('CRIMINAL', 'Criminal Law'),
        ('CIVIL', 'Civil Law'),
        ('CORPORATE', 'Corporate Law'),
        ('FAMILY', 'Family Law'),
        ('REAL_ESTATE', 'Real Estate Law'),
        ('INTELLECTUAL_PROPERTY', 'Intellectual Property'),
        ('TAX', 'Tax Law'),
        ('LABOR', 'Labor Law'),
        ('IMMIGRATION', 'Immigration Law'),
        ('OTHER', 'Other'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='lawyer_profile')
    specialization = models.CharField(max_length=50, choices=SPECIALIZATION_CHOICES)
    experience_years = models.IntegerField(default=0)
    bar_number = models.CharField(max_length=100, unique=True)
    bio = models.TextField(blank=True)
    hourly_rate = models.DecimalField(max_digits=10, decimal_places=2)
    location = models.CharField(max_length=200)
    languages = models.JSONField(default=list)
    education = models.JSONField(default=list)
    certifications = models.JSONField(default=list)
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.0)
    total_reviews = models.IntegerField(default=0)
    is_verified = models.BooleanField(default=False)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'lawyer_profiles'
    
    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name} - {self.specialization}"


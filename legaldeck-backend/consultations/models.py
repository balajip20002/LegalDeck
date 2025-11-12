from django.db import models
from accounts.models import User
from lawyers.models import LawyerProfile

class Consultation(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('ACCEPTED', 'Accepted'),
        ('REJECTED', 'Rejected'),
        ('COMPLETED', 'Completed'),
        ('CANCELLED', 'Cancelled'),
    ]
    
    client = models.ForeignKey(User, on_delete=models.CASCADE, related_name='client_consultations')
    lawyer = models.ForeignKey(LawyerProfile, on_delete=models.CASCADE, related_name='lawyer_consultations')
    subject = models.CharField(max_length=200)
    description = models.TextField()
    scheduled_at = models.DateTimeField()
    duration_minutes = models.IntegerField(default=60)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    meeting_link = models.URLField(blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'consultations'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.client.email} - {self.lawyer.user.email} - {self.subject}"


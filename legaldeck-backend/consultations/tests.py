from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from accounts.models import User
from lawyers.models import LawyerProfile
from .models import Consultation
from datetime import datetime, timedelta

class ConsultationTestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.client_user = User.objects.create_user(
            email='client@example.com',
            password='testpass123',
            first_name='Client',
            last_name='Test',
            role='CLIENT'
        )
        self.lawyer_user = User.objects.create_user(
            email='lawyer@example.com',
            password='testpass123',
            first_name='Lawyer',
            last_name='Test',
            role='LAWYER'
        )
        self.lawyer_profile = LawyerProfile.objects.create(
            user=self.lawyer_user,
            specialization='CRIMINAL',
            experience_years=5,
            bar_number='BAR123',
            hourly_rate=150.00,
            location='New York, NY'
        )

    def test_create_consultation(self):
        self.client.force_authenticate(user=self.client_user)
        url = reverse('consultation-list')
        data = {
            'lawyer_id': self.lawyer_profile.pk,
            'subject': 'Test Consultation',
            'description': 'Test description',
            'scheduled_at': (datetime.now() + timedelta(days=1)).isoformat(),
            'duration_minutes': 60,
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)


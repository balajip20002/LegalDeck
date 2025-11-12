from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from accounts.models import User
from .models import LawyerProfile

class LawyerProfileTestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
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

    def test_list_lawyers(self):
        url = reverse('lawyer-profile-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_get_lawyer_detail(self):
        url = reverse('lawyer-profile-detail', kwargs={'pk': self.lawyer_profile.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['specialization'], 'CRIMINAL')


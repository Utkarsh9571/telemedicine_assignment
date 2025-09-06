# appointments/tests.py

from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from users.models import NewUser
from appointments.models import Appointment

class AppointmentTests(APITestCase):
    def setUp(self):
        # Create a patient and a doctor to use in the tests
        self.patient = NewUser.objects.create_user(username='testpatient', password='testpassword', role='patient')
        self.doctor = NewUser.objects.create_user(username='testdoctor', password='testpassword', role='doctor')
        # Get a token for the patient to use for authentication
        response = self.client.post(reverse('token_obtain_pair'), {'username': 'testpatient', 'password': 'testpassword'}, format='json')
        self.access_token = response.data['access']
        # Set the Authorization header for all subsequent requests
        self.client.credentials(HTTP_AUTHORIZATION='Bearer ' + self.access_token)
    
    def test_create_appointment(self):
        """
        Ensure we can create a new appointment as an authenticated user.
        """
        data = {
            'patient': self.patient.id,
            'doctor': self.doctor.id,
        }
        response = self.client.post(reverse('appointment-list-create'), data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Appointment.objects.count(), 1)
        self.assertEqual(Appointment.objects.get().patient, self.patient)
        self.assertEqual(Appointment.objects.get().doctor, self.doctor)
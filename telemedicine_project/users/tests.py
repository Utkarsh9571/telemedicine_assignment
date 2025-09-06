from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from .models import NewUser

class UserTests(APITestCase):
    def test_create_user(self):
        # Ensure we can create a new user account.

        data = {'username':'testuser', 'email':'test@example.com', 'password': 'testpassword', 'role': 'doctor'}
        response = self.client.post(reverse('user-register'), data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(NewUser.objects.count(), 1)
        self.assertEqual(NewUser.objects.get().username, 'testuser')
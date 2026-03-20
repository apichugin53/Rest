from django.test import TestCase
from users.serializers import UserSerializer
from users.models import User

class UserSerializerTest(TestCase):
    def setUp(self):
        self.user_data = {
            'username': 'testuser',
            'email': 'test@example.com',
            'password': 'testpass123',
            'first_name': 'Test',
            'last_name': 'User'
        }
        self.serializer = UserSerializer(data=self.user_data)

    def test_serializer_valid(self):
        self.assertTrue(self.serializer.is_valid())

    def test_serializer_save(self):
        if self.serializer.is_valid():
            user = self.serializer.save()
            self.assertEqual(user.username, self.user_data['username'])
            self.assertEqual(user.email, self.user_data['email'])

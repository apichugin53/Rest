from django.test import TestCase
from users.models import User

class UserModelTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_user_creation(self):
        user = User.objects.get(username='testuser')
        self.assertEqual(user.email, 'test@example.com')
        self.assertEqual(user.role, 'user')

    def test_string_representation(self):
        user = User.objects.get(username='testuser')
        self.assertEqual(str(user), 'testuser')

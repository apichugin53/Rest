from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework_simplejwt.tokens import AccessToken

User = get_user_model()


class BaseTestCase(APITestCase):
    @classmethod
    def setUpClass(cls):
        cls.creds = {
            'admin': {'username': 'admin', 'password': 'pass'},
            'moderator': {'username': 'moderator', 'password': 'pass'},
            'user': {'username': 'user', 'password': 'pass'},
            'user2': {'username': 'user2', 'password': 'pass'},
        }
        super().setUpClass()

    @classmethod
    def setUpTestData(cls):
        super().setUpTestData()
        cls.users = {
            'admin': User.objects.create_superuser(**cls.creds['admin']),
            'moderator': User.objects.create_user(**{'is_staff': True, **cls.creds['moderator']}),
            'user': User.objects.create_user(**cls.creds['user']),
            'user2': User.objects.create_user(**cls.creds['user2']),
        }

    def _reverse_auth(self, user, url_name, kwargs=None):
        token = AccessToken.for_user(user)
        self.client.credentials(HTTP_AUTHORIZATION='Bearer ' + str(token))
        return reverse(url_name, kwargs=kwargs)

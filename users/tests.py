from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status

from core.tests import BaseTestCase

User = get_user_model()


class UsersTestCase(BaseTestCase):
    def test_create_new_201(self):
        request_url = reverse('user-list')
        new_creds = {'username': 'test', 'password': 'pass'}

        response = self.client.post(request_url, data=new_creds)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['username'], new_creds['username'])
        self.assertEqual(User.objects.count(), len(self.users) + 1)

    def test_create_existent_400(self):
        request_url = reverse('user-list')

        response = self.client.post(request_url, data=self.creds['user'])

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_create_no_required_data_400(self):
        request_url = reverse('user-list')

        response = self.client.post(request_url)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_list_anonymous_401(self):
        request_url = reverse('user-list')

        response = self.client.get(request_url)

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_list_authenticated_200(self):
        request_url = self._reverse_auth(self.users['user'], 'user-list')

        response = self.client.get(request_url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['count'], len(self.users))

    def test_get_anonymous_401(self):
        request_url = reverse('user-detail', kwargs={'pk': self.users['user'].pk})

        response = self.client.get(request_url)

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_get_authenticated_200(self):
        user = self.users['user']
        request_url = self._reverse_auth(user, 'user-detail', kwargs={'pk': user.pk})

        response = self.client.get(request_url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['username'], user.username)

    def test_delete_by_superuser_204(self):
        user = self.users['user']
        request_url = self._reverse_auth(self.users['admin'], 'user-detail', kwargs={'pk': user.pk})

        response = self.client.delete(request_url)

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertIsNone(User.objects.filter(pk=user.pk).first())

    def test_delete_self_403(self):
        user = self.users['admin']
        request_url = self._reverse_auth(user, 'user-detail', kwargs={'pk': user.pk})

        response = self.client.delete(request_url)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_delete_by_not_superuser_403(self):
        request_url = self._reverse_auth(self.users['moderator'], 'user-detail', kwargs={'pk': self.users['user'].pk})

        response = self.client.delete(request_url)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_update_data_by_self_200(self):
        user = self.users['user']
        request_url = self._reverse_auth(user, 'user-detail', kwargs={'pk': user.pk})
        new_data = {
            'password': 'pass',
            'email': 'new@email.com'
        }

        response = self.client.put(request_url, data=new_data)
        user.refresh_from_db()

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['username'], user.username)
        self.assertEqual(response.data['email'], new_data['email'])
        self.assertEqual(user.email, new_data['email'])

    def test_update_no_required_data_400(self):
        user = self.users['user']
        request_url = self._reverse_auth(user, 'user-detail', kwargs={'pk': user.pk})
        new_data = {'email': 'new@email.com'}

        response = self.client.put(request_url, data=new_data)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_update_data_by_other_403(self):
        user = self.users['user']
        actor = self.users['moderator']
        request_url = self._reverse_auth(actor, 'user-detail', kwargs={'pk': user.pk})
        new_data = {
            'password': 'pass',
            'email': 'new@email.com'
        }

        response = self.client.put(request_url, data=new_data)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_partial_update_data_by_self_200(self):
        user = self.users['user']
        request_url = self._reverse_auth(user, 'user-detail', kwargs={'pk': user.pk})
        new_data = {'email': 'new@email.com'}

        response = self.client.patch(request_url, data=new_data)
        user.refresh_from_db()

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['username'], user.username)
        self.assertEqual(response.data['email'], new_data['email'])
        self.assertEqual(user.email, new_data['email'])

    def test_partial_update_data_by_other_403(self):
        user = self.users['user']
        actor = self.users['moderator']
        request_url = self._reverse_auth(actor, 'user-detail', kwargs={'pk': user.pk})
        new_data = {'email': 'new@email.com'}

        response = self.client.patch(request_url, data=new_data)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_status_by_staff_200(self):
        actor = self.users['moderator']
        user = self.users['user']
        request_url = self._reverse_auth(actor, 'user-status', kwargs={'pk': user.pk})

        response = self.client.get(request_url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('is_active', response.data)
        self.assertIn('is_staff', response.data)
        self.assertIn('is_superuser', response.data)

    def test_status_by_not_staff_403(self):
        actor = self.users['user']
        user = self.users['user2']
        request_url = self._reverse_auth(actor, 'user-status', kwargs={'pk': user.pk})

        response = self.client.get(request_url)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_set_status_active_by_staff_200(self):
        actor = self.users['moderator']
        user = self.users['user']
        request_url = self._reverse_auth(actor, 'user-status', kwargs={'pk': user.pk})
        new_data = {'is_active': False}

        response = self.client.post(request_url, data=new_data)
        user.refresh_from_db()

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['is_active'], new_data['is_active'])
        self.assertEqual(user.is_active, new_data['is_active'])

    def test_set_status_role_by_superuser_200(self):
        actor = self.users['admin']
        user = self.users['user']
        request_url = self._reverse_auth(actor, 'user-status', kwargs={'pk': user.pk})
        new_data_list = [
            {'is_staff': True},
            {'is_superuser': True},
        ]

        for new_data in new_data_list:
            with self.subTest(new_data=new_data):
                response = self.client.post(request_url, data=new_data)
                user.refresh_from_db()
                for key, value in new_data.items():
                    self.assertEqual(response.status_code, status.HTTP_200_OK)
                    self.assertEqual(response.data[key], value)
                    self.assertEqual(getattr(user, key), value)

    def test_set_status_by_not_staff_403(self):
        actor = self.users['user']
        user = self.users['user2']
        request_url = self._reverse_auth(actor, 'user-status', kwargs={'pk': user.pk})
        new_data_list = [
            {'is_active': False},
            {'is_staff': False},
            {'is_superuser': False},
        ]

        for new_data in new_data_list:
            with self.subTest(new_data=new_data):
                response = self.client.post(request_url, data=new_data)
                self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_set_status_active_of_superuser_by_not_superuser_403(self):
        actor = self.users['moderator']
        user = self.users['admin']
        request_url = self._reverse_auth(actor, 'user-status', kwargs={'pk': user.pk})
        new_data = {'is_active': False}

        response = self.client.post(request_url, data=new_data)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_set_status_role_by_not_superuser_403(self):
        actor = self.users['moderator']
        user = self.users['user']
        request_url = self._reverse_auth(actor, 'user-status', kwargs={'pk': user.pk})
        new_data_list = [
            {'is_staff': False},
            {'is_superuser': False},
        ]

        for new_data in new_data_list:
            with self.subTest(new_data=new_data):
                response = self.client.post(request_url, data=new_data)
                self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_set_status_by_self_403(self):
        user = self.users['admin']
        request_url = self._reverse_auth(user, 'user-status', kwargs={'pk': user.pk})
        new_data_list = [
            {'is_active': False},
            {'is_staff': False},
            {'is_superuser': False},
        ]

        for new_data in new_data_list:
            with self.subTest(new_data=new_data):
                response = self.client.post(request_url, data=new_data)
                self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

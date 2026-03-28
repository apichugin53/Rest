from django.urls import reverse
from rest_framework import status

from core.tests import BaseTestCase
from quiz.models import Section
from quiz.tests import create_sections


class SectionsTestCase(BaseTestCase):
    @classmethod
    def setUpTestData(cls):
        super().setUpTestData()
        cls.sections = create_sections(3)

    def test_list_anonymous_401(self):
        request_url = reverse('section-list')

        response = self.client.get(request_url)

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_list_authenticated_200(self):
        request_url = self._reverse_auth(self.users['user'], 'section-list')

        response = self.client.get(request_url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['count'], len(self.sections))

    def test_create_by_staff_201(self):
        request_url = self._reverse_auth(self.users['moderator'], 'section-list')
        new_section_data = {
            'title': 'New Section',
            'description': 'New Section description',
        }

        response = self.client.post(request_url, data=new_section_data)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['title'], new_section_data['title'])
        self.assertEqual(response.data['description'], new_section_data['description'])
        self.assertEqual(Section.objects.count(), len(self.sections) + 1)

    def test_create_by_user_403(self):
        request_url = self._reverse_auth(self.users['user'], 'section-list')
        new_section_data = {
            'title': 'New Section',
            'description': 'New Section description',
        }

        response = self.client.post(request_url, data=new_section_data)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_create_existent_400(self):
        request_url = self._reverse_auth(self.users['moderator'], 'section-list')
        new_section_data = {
            'title': self.sections[0].title,
            'description': 'New Section description',
        }

        response = self.client.post(request_url, data=new_section_data)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_create_no_required_data_400(self):
        request_url = self._reverse_auth(self.users['moderator'], 'section-list')
        new_section_data = {
            'description': 'New Section description',
        }

        response = self.client.post(request_url, data=new_section_data)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_get_anonymous_401(self):
        request_url = reverse('section-detail', kwargs={'pk': self.sections[0].pk})

        response = self.client.get(request_url)

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_get_authenticated_200(self):
        section = self.sections[0]
        request_url = self._reverse_auth(self.users['user'], 'section-detail', kwargs={'pk': section.pk})

        response = self.client.get(request_url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], section.title)

    def test_delete_by_staff_204(self):
        section = self.sections[0]
        request_url = self._reverse_auth(self.users['moderator'], 'section-detail', kwargs={'pk': section.pk})

        response = self.client.delete(request_url)

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertIsNone(Section.objects.filter(pk=section.pk).first())

    def test_delete_by_user_403(self):
        section = self.sections[0]
        request_url = self._reverse_auth(self.users['user'], 'section-detail', kwargs={'pk': section.pk})

        response = self.client.delete(request_url)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_update_by_staff_200(self):
        section = self.sections[0]
        data = {
            'title': 'New Title',
            'description': 'New Description',
        }
        request_url = self._reverse_auth(self.users['moderator'], 'section-detail', kwargs={'pk': section.pk})

        response = self.client.put(request_url, data=data)
        section.refresh_from_db()

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], data['title'])
        self.assertEqual(response.data['description'], data['description'])
        self.assertEqual(section.title, data['title'])
        self.assertEqual(section.description, data['description'])

    def test_update_no_required_data_400(self):
        section = self.sections[0]
        request_url = self._reverse_auth(self.users['moderator'], 'section-detail', kwargs={'pk': section.pk})

        response = self.client.put(request_url, data={'description': 'New Description'})

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_update_by_user_403(self):
        section = self.sections[0]
        data = {
            'title': 'New Title',
            'description': 'New Description',
        }
        request_url = self._reverse_auth(self.users['user'], 'section-detail', kwargs={'pk': section.pk})

        response = self.client.put(request_url, data=data)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_partial_update_by_staff_200(self):
        section = self.sections[0]
        data = {
            'description': 'New Description',
        }
        request_url = self._reverse_auth(self.users['moderator'], 'section-detail', kwargs={'pk': section.pk})

        response = self.client.patch(request_url, data=data)
        section.refresh_from_db()

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['description'], data['description'])
        self.assertEqual(section.description, data['description'])

    def test_partial_update_by_user_403(self):
        section = self.sections[0]
        data = {
            'description': 'New Description',
        }
        request_url = self._reverse_auth(self.users['user'], 'section-detail', kwargs={'pk': section.pk})

        response = self.client.patch(request_url, data=data)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

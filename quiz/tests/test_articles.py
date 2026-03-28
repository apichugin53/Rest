from django.urls import reverse
from rest_framework import status

from core.tests import BaseTestCase
from quiz.models import Article
from quiz.tests import create_sections, create_articles


class ArticlesTestCase(BaseTestCase):
    @classmethod
    def setUpTestData(cls):
        super().setUpTestData()
        cls.sections = create_sections(1)
        cls.articles = create_articles(3, cls.sections)

    def test_list_anonymous_401(self):
        request_url = reverse('article-list')

        response = self.client.get(request_url)

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_list_authenticated_200(self):
        request_url = self._reverse_auth(self.users['user'], 'article-list')

        response = self.client.get(request_url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['count'], len(self.articles))

    def test_create_by_staff_201(self):
        request_url = self._reverse_auth(self.users['moderator'], 'article-list')
        new_article_data = {
            'title': 'New article',
            'body': 'New article body',
            'section': reverse('section-detail', kwargs={'pk': self.sections[0].pk}),
        }

        response = self.client.post(request_url, data=new_article_data)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['title'], new_article_data['title'])
        self.assertEqual(response.data['body'], new_article_data['body'])
        self.assertEqual(Article.objects.count(), len(self.articles) + 1)

    def test_create_by_user_403(self):
        request_url = self._reverse_auth(self.users['user'], 'article-list')
        new_section_data = {
            'title': 'New Article',
            'body': 'New Article body',
        }

        response = self.client.post(request_url, data=new_section_data)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_create_existent_400(self):
        request_url = self._reverse_auth(self.users['moderator'], 'article-list')
        new_section_data = {
            'title': self.articles[0].title,
            'body': 'New Article body',
        }

        response = self.client.post(request_url, data=new_section_data)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_create_no_required_data_400(self):
        request_url = self._reverse_auth(self.users['moderator'], 'article-list')
        new_section_data = {
            'body': 'New Article body',
        }

        response = self.client.post(request_url, data=new_section_data)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_get_anonymous_401(self):
        request_url = reverse('article-detail', kwargs={'pk': self.articles[0].pk})

        response = self.client.get(request_url)

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_get_authenticated_200(self):
        article = self.articles[0]
        request_url = self._reverse_auth(self.users['user'], 'article-detail', kwargs={'pk': article.pk})

        response = self.client.get(request_url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], article.title)

    def test_delete_by_staff_204(self):
        article = self.articles[0]
        request_url = self._reverse_auth(self.users['moderator'], 'article-detail', kwargs={'pk': article.pk})

        response = self.client.delete(request_url)

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertIsNone(Article.objects.filter(pk=article.pk).first())

    def test_delete_by_user_403(self):
        article = self.articles[0]
        request_url = self._reverse_auth(self.users['user'], 'article-detail', kwargs={'pk': article.pk})

        response = self.client.delete(request_url)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_update_by_staff_200(self):
        article = self.articles[0]
        data = {
            'title': 'New Title',
            'body': 'New body',
            'section': reverse('section-detail', kwargs={'pk': self.sections[0].pk}),
        }
        request_url = self._reverse_auth(self.users['moderator'], 'article-detail', kwargs={'pk': article.pk})

        response = self.client.put(request_url, data=data)
        article.refresh_from_db()

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], data['title'])
        self.assertEqual(response.data['body'], data['body'])
        self.assertEqual(article.title, data['title'])
        self.assertEqual(article.body, data['body'])

    def test_update_no_required_data_400(self):
        article = self.articles[0]
        request_url = self._reverse_auth(self.users['moderator'], 'article-detail', kwargs={'pk': article.pk})

        response = self.client.put(request_url, data={'body': 'New body'})

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_update_by_user_403(self):
        article = self.articles[0]
        data = {
            'title': 'New Title',
            'body': 'New body',
        }
        request_url = self._reverse_auth(self.users['user'], 'article-detail', kwargs={'pk': article.pk})

        response = self.client.put(request_url, data=data)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_partial_update_by_staff_200(self):
        article = self.articles[0]
        data = {
            'body': 'New body',
        }
        request_url = self._reverse_auth(self.users['moderator'], 'article-detail', kwargs={'pk': article.pk})

        response = self.client.patch(request_url, data=data)
        article.refresh_from_db()

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['body'], data['body'])
        self.assertEqual(article.body, data['body'])

    def test_partial_update_by_user_403(self):
        article = self.articles[0]
        data = {
            'body': 'New body',
        }
        request_url = self._reverse_auth(self.users['user'], 'article-detail', kwargs={'pk': article.pk})

        response = self.client.patch(request_url, data=data)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

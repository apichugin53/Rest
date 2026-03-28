from django.urls import reverse
from rest_framework import status

from core.tests import BaseTestCase
from quiz.models import Question
from quiz.tests import create_sections, create_articles, create_questions


class ArticlesTestCase(BaseTestCase):
    @classmethod
    def setUpTestData(cls):
        super().setUpTestData()
        cls.articles = create_articles(1, create_sections(1))
        cls.questions = create_questions(1, cls.articles)

    def test_list_anonymous_401(self):
        request_url = reverse('question-list')

        response = self.client.get(request_url)

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_list_authenticated_200(self):
        request_url = self._reverse_auth(self.users['user'], 'question-list')

        response = self.client.get(request_url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['count'], len(self.questions))

    def test_create_by_staff_201(self):
        request_url = self._reverse_auth(self.users['moderator'], 'question-list')
        new_article_data = {
            'title': 'New Title',
            'body': 'New body',
            'answer': 'New answer',
            'article': reverse('article-detail', kwargs={'pk': self.articles[0].pk}),
        }

        response = self.client.post(request_url, data=new_article_data)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['title'], new_article_data['title'])
        self.assertEqual(response.data['body'], new_article_data['body'])
        self.assertEqual(Question.objects.count(), len(self.questions) + 1)

    def test_create_by_user_403(self):
        request_url = self._reverse_auth(self.users['user'], 'question-list')
        new_section_data = {
            'title': 'New Question',
            'body': 'New Question body',
        }

        response = self.client.post(request_url, data=new_section_data)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_create_existent_400(self):
        request_url = self._reverse_auth(self.users['moderator'], 'question-list')
        new_section_data = {
            'title': self.questions[0].title,
            'body': 'New Question body',
        }

        response = self.client.post(request_url, data=new_section_data)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_create_no_required_data_400(self):
        request_url = self._reverse_auth(self.users['moderator'], 'question-list')
        new_section_data = {
            'body': 'New Question body',
        }

        response = self.client.post(request_url, data=new_section_data)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_get_anonymous_401(self):
        request_url = reverse('question-detail', kwargs={'pk': self.questions[0].pk})

        response = self.client.get(request_url)

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_get_authenticated_200(self):
        question = self.questions[0]
        request_url = self._reverse_auth(self.users['user'], 'question-detail', kwargs={'pk': question.pk})

        response = self.client.get(request_url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], question.title)

    def test_delete_by_staff_204(self):
        question = self.questions[0]
        request_url = self._reverse_auth(self.users['moderator'], 'question-detail', kwargs={'pk': question.pk})

        response = self.client.delete(request_url)

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertIsNone(Question.objects.filter(pk=question.pk).first())

    def test_delete_by_user_403(self):
        question = self.questions[0]
        request_url = self._reverse_auth(self.users['user'], 'question-detail', kwargs={'pk': question.pk})

        response = self.client.delete(request_url)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_update_by_staff_200(self):
        question = self.questions[0]
        data = {
            'title': 'New Title',
            'body': 'New body',
            'answer': 'New answer',
            'article': reverse('article-detail', kwargs={'pk': self.articles[0].pk}),
        }
        request_url = self._reverse_auth(self.users['moderator'], 'question-detail', kwargs={'pk': question.pk})

        response = self.client.put(request_url, data=data)
        question.refresh_from_db()

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], data['title'])
        self.assertEqual(response.data['body'], data['body'])
        self.assertEqual(question.title, data['title'])
        self.assertEqual(question.body, data['body'])
        self.assertEqual(question.answer, data['answer'])

    def test_update_no_required_data_400(self):
        question = self.questions[0]
        request_url = self._reverse_auth(self.users['moderator'], 'question-detail', kwargs={'pk': question.pk})

        response = self.client.put(request_url, data={'body': 'New body'})

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_update_by_user_403(self):
        question = self.questions[0]
        data = {
            'title': 'New Title',
            'body': 'New body',
        }
        request_url = self._reverse_auth(self.users['user'], 'question-detail', kwargs={'pk': question.pk})

        response = self.client.put(request_url, data=data)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_partial_update_by_staff_200(self):
        question = self.questions[0]
        data = {
            'body': 'New body',
        }
        request_url = self._reverse_auth(self.users['moderator'], 'question-detail', kwargs={'pk': question.pk})

        response = self.client.patch(request_url, data=data)
        question.refresh_from_db()

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['body'], data['body'])
        self.assertEqual(question.body, data['body'])

    def test_partial_update_by_user_403(self):
        question = self.questions[0]
        request_url = self._reverse_auth(self.users['user'], 'question-detail', kwargs={'pk': question.pk})

        response = self.client.patch(request_url, data={'body': 'New body'})

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_answer_ok_result_true_200(self):
        question = self.questions[0]
        request_url = self._reverse_auth(self.users['user'], 'question-detail', kwargs={'pk': question.pk})

        response = self.client.post(request_url, data={'user_answer': question.answer})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(response.data['result'])
        self.assertEqual(response.data['user_answer'], question.answer)

    def test_answer_bad_result_false_200(self):
        question = self.questions[0]
        request_url = self._reverse_auth(self.users['user'], 'question-detail', kwargs={'pk': question.pk})

        response = self.client.post(request_url, data={'user_answer': 'no answer'})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertFalse(response.data['result'])
        self.assertNotEqual(response.data['user_answer'], question.answer)

    def test_answer_anonymous_401(self):
        question = self.questions[0]
        request_url = reverse('question-detail', kwargs={'pk': question.pk})

        response = self.client.post(request_url)

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

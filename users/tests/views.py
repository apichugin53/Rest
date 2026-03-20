from django.test import TestCase, Client
from django.urls import reverse
from listings.models import Listing, Category
from users.models import User

class ListingViewsTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.category = Category.objects.create(name='Electronics')
        self.listing = Listing.objects.create(
            title='Test Listing',
            description='Test description',
            price=100.00,
            category=self.category,
            owner=self.user
        )

    def test_listing_list_view(self):
        response = self.client.get(reverse('listing-list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Listing')

    def test_listing_detail_view(self):
        response = self.client.get(
            reverse('listing-detail', kwargs={'pk': self.listing.pk})
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test description')

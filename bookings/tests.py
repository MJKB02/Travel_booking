from django.test import TestCase
from django.contrib.auth.models import User
from django.utils import timezone
from .models import TravelOption, Booking

class BookingTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='alice', password='password123')
        self.trip = TravelOption.objects.create(
            type='Bus', source='Pune', destination='Mumbai',
            departure_datetime=timezone.now(),
            price=1000, available_seats=5
        )

    def test_booking_reduces_seats(self):
        self.client.login(username='alice', password='password123')
        resp = self.client.post(f'/book/{self.trip.id}/', {'num_seats': 2}, follow=True)
        self.trip.refresh_from_db()
        self.assertEqual(self.trip.available_seats, 3)

    def test_cancel_refunds_seats(self):
        self.client.login(username='alice', password='password123')
        self.client.post(f'/book/{self.trip.id}/', {'num_seats': 2}, follow=True)
        booking = Booking.objects.first()
        self.client.get(f'/cancel/{booking.id}/', follow=True)
        self.trip.refresh_from_db()
        self.assertEqual(self.trip.available_seats, 5)

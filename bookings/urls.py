from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('options/', views.travel_options, name='travel_options'),
    path('book/<int:pk>/', views.book, name='book'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
    path('cancel/<int:pk>/', views.cancel_booking, name='cancel_booking'),
]

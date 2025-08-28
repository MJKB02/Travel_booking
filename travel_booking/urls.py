from django.contrib import admin
from django.urls import path, include
from bookings import views as bviews
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/login/', auth_views.LoginView.as_view(template_name='bookings/login.html'), name='login'),
    path('accounts/logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('accounts/password_change/', auth_views.PasswordChangeView.as_view(template_name='bookings/password_change.html'), name='password_change'),
    path('accounts/password_change/done/', auth_views.PasswordChangeDoneView.as_view(template_name='bookings/password_change_done.html'), name='password_change_done'),
    path('accounts/register/', bviews.register, name='register'),
    path('profile/', bviews.profile, name='profile'),
    path('', include('bookings.urls')),
]

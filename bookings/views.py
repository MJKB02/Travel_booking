from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.core.paginator import Paginator

from .forms import RegisterForm, ProfileForm, BookingForm
from .models import TravelOption, Booking, Profile

def home(request):
    return render(request, 'bookings/home.html')

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            Profile.objects.create(user=user)
            login(request, user)
            messages.success(request, 'Registration successful. Welcome!')
            return redirect('home')
    else:
        form = RegisterForm()
    return render(request, 'bookings/register.html', {'form': form})

@login_required
def profile(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        pform = ProfileForm(request.POST, instance=profile)
        if pform.is_valid():
            # Update core user fields if provided
            request.user.first_name = pform.cleaned_data.get('first_name', request.user.first_name)
            request.user.last_name = pform.cleaned_data.get('last_name', request.user.last_name)
            request.user.email = pform.cleaned_data.get('email', request.user.email)
            request.user.save()
            pform.save()
            messages.success(request, 'Profile updated')
            return redirect('profile')
    else:
        initial = {'first_name': request.user.first_name, 'last_name': request.user.last_name, 'email': request.user.email}
        pform = ProfileForm(instance=profile, initial=initial)
    return render(request, 'bookings/profile.html', {'form': pform})

def travel_options(request):
    qs = TravelOption.objects.all()
    t = request.GET.get('type')
    src = request.GET.get('source')
    dst = request.GET.get('destination')
    date = request.GET.get('date')

    if t:
        qs = qs.filter(type=t)
    if src:
        qs = qs.filter(source__icontains=src)
    if dst:
        qs = qs.filter(destination__icontains=dst)
    if date:
        # filter by date portion
        qs = qs.filter(departure_datetime__date=date)

    paginator = Paginator(qs, 10)
    page = request.GET.get('page')
    items = paginator.get_page(page)
    return render(request, 'bookings/travel_options.html', {
        'items': items,
        'filters': {'type': t or '', 'source': src or '', 'destination': dst or '', 'date': date or ''}
    })

@login_required
def book(request, pk):
    option = get_object_or_404(TravelOption, pk=pk)
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            num = form.cleaned_data['num_seats']
            if num < 1:
                messages.error(request, 'Number of seats must be at least 1.')
                return redirect('book', pk=pk)
            with transaction.atomic():
                # Refetch with lock to avoid race conditions
                opt = TravelOption.objects.select_for_update().get(pk=option.pk)
                if opt.available_seats < num:
                    messages.error(request, f'Only {opt.available_seats} seats left.')
                    return redirect('book', pk=pk)
                total = opt.price * num
                booking = Booking.objects.create(
                    user=request.user,
                    travel_option=opt,
                    num_seats=num,
                    total_price=total,
                    status='Confirmed'
                )
                opt.available_seats -= num
                opt.save()
            messages.success(request, 'Booking confirmed!')
            return redirect('my_bookings')
    else:
        form = BookingForm()
    return render(request, 'bookings/booking_form.html', {'option': option, 'form': form})

@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user).select_related('travel_option')
    current = bookings.filter(status='Confirmed')
    past = bookings.filter(status='Cancelled')
    return render(request, 'bookings/my_bookings.html', {'current': current, 'past': past})

@login_required
def cancel_booking(request, pk):
    booking = get_object_or_404(Booking, pk=pk, user=request.user)
    if booking.status == 'Cancelled':
        messages.info(request, 'Booking already cancelled.')
        return redirect('my_bookings')
    with transaction.atomic():
        booking.status = 'Cancelled'
        booking.save()
        opt = TravelOption.objects.select_for_update().get(pk=booking.travel_option.pk)
        opt.available_seats += booking.num_seats
        opt.save()
    messages.success(request, 'Booking cancelled. Seats refunded to availability.')
    return redirect('my_bookings')

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from services.models import Service
from .models import Booking

@login_required
def book_service(request, service_id):
    service = get_object_or_404(Service, id=service_id)

    if request.method == 'POST':
        # Create booking
        Booking.objects.create(
            user=request.user,
            service=service,
        )
        messages.success(request, f"Successfully booked {service.profession}!")
        return redirect('my_bookings')

    return render(request, 'bookings/book.html', {'service': service})

@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'bookings/booking_list.html', {'bookings': bookings})
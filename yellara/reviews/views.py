from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Review
from bookings.models import Booking

@login_required
def add_review(request, booking_id):
    booking = Booking.objects.get(id=booking_id)

    if request.method == 'POST':
        Review.objects.create(
            booking=booking,
            user=request.user,
            rating=request.POST['rating'],
            comment=request.POST['comment']
        )
        return redirect('my_bookings')

    return render(request, 'reviews/add_review.html', {'booking': booking})
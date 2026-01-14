from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from bookings.models import Booking
import razorpay
from django.conf import settings

@login_required
def pay(request, booking_id):
    booking = Booking.objects.get(id=booking_id)
    client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))

    amount = booking.service.price * 100  # in paise

    payment = client.order.create({
        "amount": amount,
        "currency": "INR",
        "payment_capture": "1"
    })

    booking.order_id = payment['id']
    booking.save()

    return render(request, 'payments/pay.html', {'booking': booking, 'payment': payment})

@login_required
def payment_success(request):
    messages.success(request, "Payment successful!")
    return redirect('dashboard')
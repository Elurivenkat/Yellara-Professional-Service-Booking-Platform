from django.urls import path
from .views import pay, payment_success

urlpatterns = [
    path('pay/<int:booking_id>/', pay, name='pay'),
    path('success/', payment_success, name='payment_success'),
]
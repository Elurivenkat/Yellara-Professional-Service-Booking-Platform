from django.urls import path
from .views import book_service, my_bookings

urlpatterns = [
    path('', my_bookings, name='my_bookings'),  # /bookings/ = list
    path('book/<int:service_id>/', book_service, name='book_service'),
]
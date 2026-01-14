from django.contrib import admin
from .models import Booking

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('user', 'service', 'created_at', 'status')  # Removed 'date'
    list_filter = ('created_at', 'status')  # Removed 'date'
    search_fields = ('user__username', 'service__profession')
    readonly_fields = ('created_at',)
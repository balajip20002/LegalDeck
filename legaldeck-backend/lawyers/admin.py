from django.contrib import admin
from .models import LawyerProfile

@admin.register(LawyerProfile)
class LawyerProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'specialization', 'location', 'hourly_rate', 'rating', 'is_verified')
    list_filter = ('specialization', 'is_verified', 'is_available')
    search_fields = ('user__email', 'user__first_name', 'user__last_name', 'bar_number')


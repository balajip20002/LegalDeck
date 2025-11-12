from django.contrib import admin
from .models import Consultation

@admin.register(Consultation)
class ConsultationAdmin(admin.ModelAdmin):
    list_display = ('subject', 'client', 'lawyer', 'status', 'scheduled_at', 'created_at')
    list_filter = ('status', 'scheduled_at', 'created_at')
    search_fields = ('subject', 'client__email', 'lawyer__user__email')


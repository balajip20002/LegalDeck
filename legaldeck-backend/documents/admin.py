from django.contrib import admin
from .models import Document

@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ('title', 'file_name', 'uploaded_by', 'file_size', 'created_at')
    list_filter = ('file_type', 'created_at')
    search_fields = ('title', 'file_name', 'uploaded_by__email')


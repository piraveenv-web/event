from django.contrib import admin
from .models import Registration

@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ("full_name", "email", "phone", "event_name", "registered_at")
    search_fields = ("full_name", "email")
    list_filter = ("event_name",)

from django.contrib import admin

from .models import Device


@admin.register(Device)
class DeviceAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'is_on', 'created_at')
    list_filter = ('category', 'is_on')
    search_fields = ('name',)

from django.contrib import admin
from .models import Equipment


@admin.register(Equipment)
class EquipmentAdmin(admin.ModelAdmin):
    list_display = ("name", "type", "job", "set_name")
    list_filter = ("type", "job", "set_name")
    search_fields = ("name",)

from django.contrib import admin
from .models import Local

@admin.register(Local)
class LocalAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'departamento', 'propietario')
    search_fields = ('nombre', 'departamento')

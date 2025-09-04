

# Register your models here.
from django.contrib import admin
from .models import Author  # Importa el modelo

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('name', 'birth_date')  # Campos visibles en la lista
    search_fields = ('name',)               # Búsqueda por nombre
from django.contrib import admin
from .models import Book  # Importa el modelo

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'publication_date')  # Campos visibles
    list_filter = ('publication_date',)                     # Filtros
    search_fields = ('title', 'author__name')               # Búsqueda
from django.contrib import admin
from .models import Estudante


@admin.register(Estudante)
class EstudanteAdmin(admin.ModelAdmin):
    list_display = ('matricula', 'nome', 'data_nascimento', 'curso')
    search_fields = ('matricula', 'nome', 'curso')
    list_filter = ('curso',)
    filter_horizontal = ('docentes',)
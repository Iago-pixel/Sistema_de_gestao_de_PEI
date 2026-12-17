from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),

    path(
        'estudantes/',
        views.estudantes,
        name='estudantes'
    ),

    path(
        'estudantes/salvar/',
        views.estudante_salvar,
        name='estudante_salvar'
    ),

    path(
        'estudantes/<int:id>/editar/',
        views.estudante_salvar,
        name='estudante_editar'
    ),
]
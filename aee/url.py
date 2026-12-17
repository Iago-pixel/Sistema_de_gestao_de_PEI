
from django.urls import path
from . import views

urlpatterns = [

    # Página inicial
    path('', views.inicio, name='inicio'),

    # Estudantes
    path('estudantes/', views.estudantes, name='estudantes'),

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

    # PEIs
    path('peis/', views.peis, name='peis'),

    path(
        'peis/salvar/',
        views.pei_salvar,
        name='pei_salvar'
    ),

    path(
        'peis/<int:id>/editar/',
        views.pei_salvar,
        name='pei_editar'
    ),

]

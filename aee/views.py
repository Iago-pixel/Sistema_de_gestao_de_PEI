
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .models import Estudante
from .forms import EstudanteForm


#@login_required
def inicio(request):
    return render(request, 'inicio.html')


#@login_required
def estudantes(request):

    lista = Estudante.objects.prefetch_related(
        'docentes'
    ).all()

    return render(request, 'estudantes/lista.html', {
        'estudantes': lista,
        'form': EstudanteForm(),
    })


#@login_required
def estudante_salvar(request, id=None):

    estudante = None

    if id:
        estudante = get_object_or_404(Estudante, pk=id)

    if request.method == 'POST':

        form = EstudanteForm(
            request.POST,
            instance=estudante
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Estudante salvo com sucesso!'
            )

            return redirect('estudantes')

    else:
        form = EstudanteForm(instance=estudante)

    lista = Estudante.objects.prefetch_related(
        'docentes'
    ).all()

    return render(request, 'estudantes/lista.html', {
        'estudantes': lista,
        'form': form,
        'estudante_edicao': estudante,
        'modal_aberto': True,
    })
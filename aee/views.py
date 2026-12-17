
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .models import Estudante, PEI
from .forms import EstudanteForm, PEIForm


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


#@login_required
def peis(request):
    lista = PEI.objects.prefetch_related(
        'estudantes'
    ).order_by('-id')

    return render(request, 'peis/lista.html', {
        'peis': lista,
        'form': PEIForm(),
    })


#@login_required
def pei_salvar(request, id=None):

    pei = None

    if id is not None:
        pei = get_object_or_404(PEI, pk=id)

    if request.method == 'POST':

        form = PEIForm(
            request.POST,
            instance=pei
        )

        if form.is_valid():

            objeto = form.save(commit=False)

            # Registra automaticamente o autor
            objeto.autor = request.user.username

            objeto.save()

            # Salva o relacionamento ManyToMany
            form.save_m2m()

            messages.success(
                request,
                'PEI salvo com sucesso!'
            )

            return redirect('peis')

    else:
        form = PEIForm(instance=pei)

    lista = PEI.objects.prefetch_related(
        'estudantes'
    ).order_by('-id')

    return render(request, 'peis/lista.html', {
        'peis': lista,
        'form': form,
        'pei_edicao': pei,
        'modal_aberto': True,
    })
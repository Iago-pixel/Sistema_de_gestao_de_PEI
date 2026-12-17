
from django import forms
from django.contrib.auth.models import User
from django.core.validators import RegexValidator

from .models import Estudante, PEI


class EstudanteForm(forms.ModelForm):

    matricula = forms.CharField(
        max_length=14,
        min_length=14,
        validators=[
            RegexValidator(
                regex=r'^\d{14}$',
                message='A matrícula deve conter exatamente 14 dígitos numéricos.'
            )
        ],
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Digite os 14 dígitos',
            'maxlength': '14',
            'minlength': '14',
            'inputmode': 'numeric',
        })
    )

    class Meta:
        model = Estudante

        fields = [
            'matricula',
            'nome',
            'data_nascimento',
            'curso',
            'necessidade',
            'ativo',
            'docentes',
        ]

        widgets = {
            'nome': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nome completo'
            }),
            'data_nascimento': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'curso': forms.TextInput(attrs={
                'class': 'form-control'
            }),
            'necessidade': forms.Select(attrs={
                'class': 'form-select'
            }),
            'ativo': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
            'docentes': forms.SelectMultiple(attrs={
                'class': 'form-select',
                'size': 4
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['docentes'].queryset = User.objects.filter(
            groups__name='docente',
            is_active=True
        ).distinct()

    def clean_matricula(self):
        matricula = self.cleaned_data['matricula']

        duplicada = Estudante.objects.filter(
            matricula=matricula
        ).exclude(
            pk=self.instance.pk
        ).exists()

        if duplicada:
            raise forms.ValidationError(
                'Esta matrícula já está cadastrada.'
            )

        return matricula


class PEIForm(forms.ModelForm):

    class Meta:
        model = PEI

        fields = [
            'estudantes',
            'periodo',
            'objetivos',
            'adaptacoes',
            'situacao',
            'versao',
        ]

        widgets = {
            'estudantes': forms.SelectMultiple(attrs={
                'class': 'form-select',
                'size': 5
            }),

            'periodo': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex.: 2026 - 1º semestre'
            }),

            'objetivos': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4
            }),

            'adaptacoes': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4
            }),

            'situacao': forms.Select(attrs={
                'class': 'form-select'
            }),

            'versao': forms.TextInput(attrs={
                'class': 'form-control'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['estudantes'].queryset = (
            Estudante.objects.filter(ativo=True).order_by('nome')
        )

        self.fields['estudantes'].required = True

    def clean_estudantes(self):

        estudantes = self.cleaned_data['estudantes']

        for estudante in estudantes:

            ja_possui_pei = estudante.peis.exclude(
                pk=self.instance.pk
            ).exists()

            if ja_possui_pei:
                raise forms.ValidationError(
                    f'O estudante {estudante.nome} já possui um PEI cadastrado.'
                )

        return estudantes

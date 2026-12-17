from django.db import models
from django.contrib.auth.models import User


class Estudante(models.Model):

    class Necessidades(models.TextChoices):
        TEA = 'TEA', 'Transtorno do Espectro Autista (TEA)'
        DI = 'DI', 'Deficiência Intelectual'
        DV = 'DV', 'Deficiência Visual'
        DA = 'DA', 'Deficiência Auditiva'
        DF = 'DF', 'Deficiência Física'
        DM = 'DM', 'Deficiência Múltipla'
        SURDOCEGUEIRA = 'SC', 'Surdocegueira'
        ALTAS_HABILIDADES = 'AH', 'Altas Habilidades/Superdotação'
        TDAH = 'TDAH', 'Transtorno do Déficit de Atenção e Hiperatividade'
        DISLEXIA = 'DIS', 'Dislexia'
        DISCALCULIA = 'DIC', 'Discalculia'
        DISGRAFIA = 'DIG', 'Disgrafia'
        DISORTOGRAFIA = 'DIO', 'Disortografia'
        OUTRA = 'OUT', 'Outra'

    matricula = models.CharField(max_length=20, unique=True)
    nome = models.CharField(max_length=150)
    data_nascimento = models.DateField()
    curso = models.CharField(max_length=100)

    necessidade = models.CharField(
        max_length=4,
        choices=Necessidades.choices
    )

    ativo = models.BooleanField(default=True)

    docentes = models.ManyToManyField(
        User,
        related_name='estudantes',
        blank=True
    )

    def __str__(self):
        return f'{self.matricula} - {self.nome}'

    class Meta:
        verbose_name = 'Estudante'
        verbose_name_plural = 'Estudantes'
        ordering = ['nome']


class PEI(models.Model):

    class Situacao(models.TextChoices):
        RASCUNHO = 'RASCUNHO', 'Rascunho'
        EM_ANALISE = 'EM_ANALISE', 'Em análise'
        APROVADO = 'APROVADO', 'Aprovado'
        DEVOLVIDO = 'DEVOLVIDO', 'Devolvido'

    estudantes = models.ManyToManyField(
        Estudante,
        related_name="peis",
        blank=True
    )

    periodo = models.CharField(max_length=100)

    objetivos = models.TextField(
        blank=True,
        null=True
    )

    adaptacoes = models.TextField(
        verbose_name="adaptações",
        blank=True,
        null=True
    )

    situacao = models.CharField(
        max_length=100,
        choices=Situacao.choices
    )

    versao = models.CharField(max_length=100)
    autor = models.CharField(max_length=100)

    class Meta:
        verbose_name = "PEI"
        verbose_name_plural = "PEIs"


class HistoricoPEI(models.Model):

    class Situacao(models.TextChoices):
        RASCUNHO = 'RASCUNHO', 'Rascunho'
        EM_ANALISE = 'EM_ANALISE', 'Em análise'
        APROVADO = 'APROVADO', 'Aprovado'
        DEVOLVIDO = 'DEVOLVIDO', 'Devolvido'

    pei = models.ForeignKey(
        PEI,
        on_delete=models.CASCADE,
        related_name="historicos",
        verbose_name="PEI"
    )

    situacao_anterior = models.CharField(
        verbose_name="Situação anterior",
        max_length=100,
        choices=Situacao.choices
    )

    situacao_nova = models.CharField(
        verbose_name="Situação nova",
        max_length=100,
        choices=Situacao.choices
    )

    usuario = models.ForeignKey(
        User,
        on_delete=models.PROTECT,
        related_name="historicos_pei",
        verbose_name="Usuário"
    )

    data_hora = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Data e hora"
    )

    justificativa = models.TextField(
        verbose_name="Justificativa"
    )

    def __str__(self):
        return f"Histórico PEI {self.pei_id} - {self.usuario.username}"

    class Meta:
        verbose_name = "Histórico do PEI"
        verbose_name_plural = "Históricos do PEI"
        ordering = ["-data_hora"]


class Acompanhamento(models.Model):

    estudante = models.ForeignKey(
        Estudante,
        on_delete=models.CASCADE,
        related_name="acompanhamentos",
        verbose_name="Estudante"
    )

    data = models.DateField(
        verbose_name="Data"
    )

    autor = models.ForeignKey(
        User,
        on_delete=models.PROTECT,
        related_name="acompanhamentos_realizados",
        verbose_name="Autor"
    )

    orientacao_pedagogica = models.TextField(
        verbose_name="Orientação pedagógica"
    )

    observacao_sigilosa = models.TextField(
        verbose_name="Observação sigilosa",
        blank=True,
        null=True
    )

    def __str__(self):
        return f"Acompanhamento - {self.estudante.nome} ({self.data})"

    class Meta:
        verbose_name = "Acompanhamento"
        verbose_name_plural = "Acompanhamentos"
        ordering = ["-data"]
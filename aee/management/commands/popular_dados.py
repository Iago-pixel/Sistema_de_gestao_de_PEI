
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User, Group
from aee.models import Estudante
from datetime import date


class Command(BaseCommand):
    help = 'Popula o banco com dados iniciais para testes'

    def handle(self, *args, **kwargs):

        # 1. Criar grupos
        grupos = [
            'equipe_aee',
            'coordenacao_aee',
            'docente',
        ]

        grupos_obj = {}

        for nome in grupos:
            grupo, _ = Group.objects.get_or_create(name=nome)
            grupos_obj[nome] = grupo

        # 2. Criar usuários
        usuarios = [
            ('aee1', 'equipe_aee'),
            ('coord1', 'coordenacao_aee'),
            ('prof1', 'docente'),
            ('prof2', 'docente'),
        ]

        usuarios_obj = {}

        for username, grupo_nome in usuarios:
            usuario, _ = User.objects.get_or_create(
                username=username
            )

            usuario.set_password('prova123')
            usuario.is_active = True
            usuario.save()

            usuario.groups.add(grupos_obj[grupo_nome])

            usuarios_obj[username] = usuario

        self.stdout.write(
            self.style.SUCCESS('Usuários criados/atualizados!')
        )

        # 3. Criar estudantes
        estudantes = [
            {
                'matricula': '20261014040001',
                'nome': 'Ana Silva',
                'data_nascimento': date(2012, 3, 15),
                'curso': 'INF',
                'ativo': True,
            },
            {
                'matricula': '20261014040002',
                'nome': 'Pedro Santos',
                'data_nascimento': date(2011, 7, 20),
                'curso': 'ADM',
                'ativo': True,
            },
            {
                'matricula': '20261014040003',
                'nome': 'Maria Oliveira',
                'data_nascimento': date(2012, 11, 5),
                'curso': 'ENF',
                'ativo': True,
            },
            {
                'matricula': '20261014040004',
                'nome': 'João Costa',
                'data_nascimento': date(2010, 5, 10),
                'curso': 'DIR',
                'ativo': True,
            },
            {
                'matricula': '20261014040005',
                'nome': 'Lucas Souza',
                'data_nascimento': date(2011, 9, 25),
                'curso': 'INF',
                'ativo': False,
            },
        ]

        estudantes_obj = []

        for dados in estudantes:
            estudante, _ = Estudante.objects.update_or_create(
                matricula=dados['matricula'],
                defaults=dados
            )
            estudantes_obj.append(estudante)

        # 4. Vincular prof1 a apenas um estudante
        estudantes_obj[0].docentes.add(
            usuarios_obj['prof1']
        )

        self.stdout.write(
            self.style.SUCCESS(
                '5 estudantes criados/atualizados!'
            )
        )

        self.stdout.write(
            self.style.SUCCESS(
                'prof1 vinculado somente à Ana Silva.'
            )
        )

        self.stdout.write(
            self.style.SUCCESS(
                'População de dados concluída!'
            )
        )

from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group


class Command(BaseCommand):

    def handle(self, *args, **kwargs):

        grupos = [
            'equipe_aee',
            'coordenacao_aee',
            'docente',
        ]

        for nome in grupos:
            grupo, criado = Group.objects.get_or_create(
                name=nome
            )

            if criado:
                self.stdout.write(
                    self.style.SUCCESS(
                        f'Grupo {nome} criado!'
                    )
                )
            else:
                self.stdout.write(
                    f'Grupo {nome} já existe.'
                )
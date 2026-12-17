
# Sistema de Gestão de PEI

Sistema desenvolvido em Django para gerenciamento de estudantes, Planos Educacionais Individualizados (PEI), docentes e acompanhamentos pedagógicos.

## 1. Requisitos

- Python 3.15
- pip
- Django

## 2. Clonar o projeto

```bash
git clone URL_DO_REPOSITORIO
cd nome-do-projeto
```

## 3. Criar ambiente virtual

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### Linux/macOS

```bash
source venv/bin/activate
```

## 4. Instalar dependências

Atualizar o pip:

```bash
python -m pip install --upgrade pip
```

Instalar Django:

```bash
pip install django
```

Caso exista um arquivo requirements.txt:

```bash
pip install -r requirements.txt
```

## 5. Configurar o banco de dados

Executar as migrações:

```bash
python manage.py makemigrations
python manage.py migrate
```

## 6. Popular o banco de dados

Para criar os grupos, usuários e estudantes de teste, execute:

```bash
python manage.py popular_dados
```

### Usuários disponíveis

| Usuário | Grupo | Senha |
|---|---|---|
| aee1 | equipe_aee | prova123 |
| coord1 | coordenacao_aee | prova123 |
| prof1 | docente | prova123 |
| prof2 | docente | prova123 |

## 7. Criar superusuário (opcional)

Para acessar o painel administrativo:

```bash
python manage.py createsuperuser
```

## 8. Executar o projeto

Inicie o servidor de desenvolvimento:

```bash
python manage.py runserver
```

Acesse o sistema:

http://127.0.0.1:8000/

Painel administrativo:

http://127.0.0.1:8000/admin/

## 9. Comandos úteis

| Comando | Descrição |
|---|---|
| `python manage.py runserver` | Inicia o servidor |
| `python manage.py makemigrations` | Cria migrações |
| `python manage.py migrate` | Aplica migrações |
| `python manage.py popular_dados` | Cria dados de teste |
| `python manage.py createsuperuser` | Cria administrador |
| `python manage.py showmigrations` | Lista migrações |
| `python manage.py check` | Verifica configurações |

## 10. Estrutura do projeto

```text
projeto/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── aee/
│   ├── management/
│   │   └── commands/
│   │       └── popular_dados.py
│   ├── migrations/
│   ├── models.py
│   ├── admin.py
│   ├── views.py
│   └── urls.py
│
├── venv/
├── manage.py
└── README.md
```

## 11. Fluxo rápido de inicialização

Após clonar o projeto, execute:

```bash
python -m venv venv
```

Ative o ambiente virtual e execute:

```bash
pip install django
python manage.py migrate
python manage.py popular_dados
python manage.py runserver
```

Pronto! O sistema estará disponível em http://127.0.0.1:8000/.

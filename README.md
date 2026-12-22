# py-drf-library-pratice
boas práticas utilizando drf em sistema para biblioteca

📚 Library Management API 

API RESTful para gerenciamento de bibliotecas, desenvolvida com Python, Django e Django REST Framework. 

O projeto permite gerenciar livros, usuários, empréstimos e pagamentos, utilizando autenticação JWT, controle de permissões, integração com Stripe, notificações via Telegram e processamento assíncrono com Celery. 

🚀 Tecnologias empregadas 

    Python 

    Django 5.2 

    Django REST Framework 

    Simple JWT 

    SQLite 

    PostgreSQL (suporte para configuração) 

    Celery 

    Redis 

    Stripe 

    Telegram Bot API 

    drf-spectacular 

    django-filter 

    python-dotenv 

    Coverage 

🏗️ Arquitetura do projeto 

O projeto utiliza uma arquitetura modular, separando as responsabilidades em aplicações independentes, organizadas por domínio. 

text 

py-drf-library-pratice/ 
│ 
├── config/ 
│   ├── __init__.py 
│   ├── settings.py 
│   ├── urls.py 
│   ├── permissions.py 
│   ├── celery.py 
│   ├── asgi.py 
│   └── wsgi.py 
│ 
├── users/ 
│   ├── migrations/ 
│   ├── models.py 
│   ├── serializers.py 
│   ├── views.py 
│   ├── permissions.py 
│   ├── urls.py 
│   └── tests.py 
│ 
├── books/ 
│   ├── migrations/ 
│   ├── models.py 
│   ├── serializers.py 
│   ├── views.py 
│   ├── urls.py 
│   └── tests.py 
│ 
├── borrowings/ 
│   ├── migrations/ 
│   ├── models.py 
│   ├── serializers.py 
│   ├── views.py 
│   ├── services.py 
│   ├── tasks.py 
│   ├── urls.py 
│   └── tests.py 
│ 
├── payments/ 
│   ├── migrations/ 
│   ├── models.py 
│   ├── serializers.py 
│   ├── views.py 
│   ├── services.py 
│   ├── permissions.py 
│   ├── urls.py 
│   └── tests.py 
│ 
├── manage.py 
├── requirements.txt 
├── .env 
├── .env.example 
├── .gitignore 
└── README.md 
 

Organização das responsabilidades 

Config 

Responsável pelas configurações gerais do projeto, incluindo URLs, autenticação, permissões compartilhadas e configuração do Celery. 

Users 

Responsável pelo gerenciamento dos usuários. 

Funcionalidades: 

    Cadastro de usuários. 

    Autenticação por e-mail e senha. 

    Geração e renovação de tokens JWT. 

    Consulta e atualização do perfil. 

    Controle de acesso entre administradores e usuários. 

Books 

Responsável pelo gerenciamento dos livros. 

Funcionalidades: 

    Cadastro de livros. 

    Consulta de livros. 

    Atualização de informações. 

    Exclusão de livros. 

    Controle de estoque. 

    Definição de valores diários de empréstimo. 

Borrowings 

Responsável pelo gerenciamento dos empréstimos. 

Funcionalidades: 

    Criação de empréstimos. 

    Controle automático de estoque. 

    Devolução de livros. 

    Identificação de empréstimos ativos. 

    Identificação de empréstimos atrasados. 

    Filtros por usuário e situação do empréstimo. 

    Notificações assíncronas via Telegram. 

As regras de negócio são centralizadas em services.py, mantendo as views responsáveis pelo processamento das requisições HTTP. 

Payments 

Responsável pelo gerenciamento dos pagamentos. 

Funcionalidades: 

    Consulta de pagamentos. 

    Criação de sessões de pagamento. 

    Integração com Stripe Checkout. 

    Confirmação de pagamentos. 

    Registro da data de pagamento. 

    Notificações de pagamento confirmado via Telegram. 

As operações de negócio e a integração com Stripe são organizadas na camada de serviços. 

🔐 Autenticação 

A API utiliza autenticação JWT (JSON Web Token) através do pacote djangorestframework-simplejwt. 

Obtenção do token 

Para autenticar um usuário, envie uma requisição: 

Endpoint: 

http 

POST /users/token/ 
 

Body: 

json 

{ 
    "email": "user@example.com", 
    "password": "12345678" 
} 
 

A resposta retorna os tokens de acesso e renovação. 

Utilização do token 

Para acessar endpoints protegidos, envie o token de acesso no cabeçalho HTTP: 

http 

Authorization: Bearer YOUR_ACCESS_TOKEN 
 

Renovação do token 

Endpoint: 

http 

POST /users/token/refresh/ 
 

Body: 

json 

{ 
    "refresh": "YOUR_REFRESH_TOKEN" 
} 
 

📖 Documentação da API 

A documentação é gerada utilizando drf-spectacular. 

Documentação 
	

Endpoint 

OpenAPI Schema 
	

/api/schema/ 

Swagger UI 
	

/api/docs/ 

ReDoc 
	

/api/redoc/ 

A interface Swagger permite visualizar e testar os endpoints diretamente pelo navegador. 

🔗 Endpoints principais 

Users 

Método 
	

Endpoint 
	

Descrição 

POST 
	

/users/ 
	

Cadastro de usuário 

GET 
	

/users/user/ 
	

Consultar perfil 

PUT 
	

/users/user/ 
	

Atualizar perfil 

PATCH 
	

/users/user/ 
	

Atualização parcial 

POST 
	

/users/token/ 
	

Obter JWT 

POST 
	

/users/token/refresh/ 
	

Renovar JWT 

Books 

Método 
	

Endpoint 
	

Descrição 

GET 
	

/books/ 
	

Listar livros 

POST 
	

/books/ 
	

Cadastrar livro 

GET 
	

/books/{id}/ 
	

Consultar livro 

PUT 
	

/books/{id}/ 
	

Atualizar livro 

PATCH 
	

/books/{id}/ 
	

Atualização parcial 

DELETE 
	

/books/{id}/ 
	

Excluir livro 

Borrowings 

Método 
	

Endpoint 
	

Descrição 

GET 
	

/borrowings/ 
	

Listar empréstimos 

POST 
	

/borrowings/ 
	

Criar empréstimo 

GET 
	

/borrowings/{id}/ 
	

Consultar empréstimo 

POST 
	

/borrowings/{id}/return/ 
	

Devolver livro 

Filtros disponíveis: 

Filtrar empréstimos ativos: 

http 

GET /borrowings/?is_active=true 
 

Filtrar empréstimos devolvidos: 

http 

GET /borrowings/?is_active=false 
 

Filtrar empréstimos por usuário: 

http 

GET /borrowings/?user_id=1 
 

Administradores podem consultar empréstimos de outros usuários, enquanto usuários comuns visualizam apenas seus próprios empréstimos. 

Payments 

Método 
	

Endpoint 
	

Descrição 

GET 
	

/payments/ 
	

Listar pagamentos 

GET 
	

/payments/{id}/ 
	

Consultar pagamento 

POST 
	

/payments/create-session/ 
	

Criar sessão Stripe 

GET 
	

/payments/success/ 
	

Confirmar pagamento 

GET 
	

/payments/cancel/ 
	

Retorno de cancelamento 

Exemplo de criação de sessão de pagamento: 

http 

POST /payments/create-session/ 
 

Body: 

json 

{ 
    "payment_id": 1 
} 
 

⚙️ Instalação e configuração 

1. Clonar o repositório 

bash 

git clone https://github.com/andrearantes/py-drf-library-pratice.git 
 
cd py-drf-library-pratice 
 

2. Criar ambiente virtual 

Windows: 

bash 

python -m venv venv 
 

Ativar: 

bash 

venv\Scripts\activate 
 

Linux/macOS: 

bash 

python -m venv venv 
 
source venv/bin/activate 
 

3. Instalar dependências 

bash 

pip install -r requirements.txt 
 

4. Configurar variáveis de ambiente 

Crie um arquivo .env na raiz do projeto: 

env 

SECRET_KEY=your-secret-key 
DEBUG=True 
 
STRIPE_SECRET_KEY=your-stripe-secret-key 
STRIPE_SUCCESS_URL=http://localhost:8000/payments/success/ 
STRIPE_CANCEL_URL=http://localhost:8000/payments/cancel/ 
 
TELEGRAM_BOT_TOKEN=your-telegram-bot-token 
TELEGRAM_CHAT_ID=your-telegram-chat-id 
 
CELERY_BROKER_URL=redis://localhost:6379/0 
 

Configure o settings.py para carregar as variáveis de ambiente, evitando manter credenciais diretamente no código. 

O arquivo .env não deve ser enviado ao GitHub. Utilize o .env.example para documentar as variáveis necessárias. 

5. Executar migrations 

bash 

python manage.py makemigrations 
 
python manage.py migrate 
 

6. Criar superusuário 

bash 

python manage.py createsuperuser 
 

7. Iniciar servidor 

bash 

python manage.py runserver 
 

A API estará disponível em: 

text 

http://127.0.0.1:8000/ 
 

⚡ Celery e Redis 

O projeto utiliza Celery para executar tarefas assíncronas, como o envio de notificações via Telegram. 

É necessário iniciar o Redis antes de executar os workers. 

Iniciar worker: 

bash 

celery -A config worker -l info 
 

Iniciar Celery Beat: 

bash 

celery -A config beat -l info 
 

O Celery Beat permite agendar a execução periódica de tarefas, como verificações de empréstimos atrasados, caso essa rotina esteja configurada no projeto. 

💳 Integração com Stripe 

A aplicação utiliza Stripe Checkout para processar pagamentos. 

Fluxo de pagamento 

    O usuário solicita uma sessão de pagamento. 

    A API cria uma sessão no Stripe. 

    O usuário é redirecionado para o checkout. 

    O pagamento é verificado. 

    O status do pagamento é atualizado. 

    Uma notificação de confirmação é enviada pelo Telegram. 

Para ambientes de produção, recomenda-se utilizar Stripe Webhooks com validação de assinatura para confirmar os pagamentos de maneira segura e confiável. 

🧪 Testes 

O projeto possui testes automatizados para verificar as principais funcionalidades da API. 

Executar todos os testes 

bash 

python manage.py test 
 

Executar testes por aplicação 

bash 

python manage.py test users 
 
python manage.py test books 
 
python manage.py test borrowings 
 
python manage.py test payments 
 

Verificar configurações do Django 

bash 

python manage.py check 
 

Executar cobertura de testes 

bash 

coverage run manage.py test 
 
coverage report 
 

Para gerar um relatório HTML: 

bash 

coverage html 
 

O relatório estará disponível no diretório htmlcov/. 

🔒 Segurança e permissões 

O projeto utiliza diferentes mecanismos para proteger os recursos da API: 

    JWT para autenticação. 

    IsAuthenticated para endpoints protegidos. 

    AllowAny para endpoints públicos. 

    Permissões específicas para administradores e proprietários dos recursos. 

    Controle de acesso aos empréstimos e pagamentos. 

    Transações atômicas para operações que envolvem estoque. 

    Variáveis de ambiente para credenciais e configurações sensíveis. 

🧹 Organização e boas práticas 

A arquitetura foi refatorada para melhorar a separação de responsabilidades e facilitar a manutenção. 

Principais decisões: 

    Separação dos domínios em aplicações independentes. 

    Centralização das permissões compartilhadas em config/permissions.py. 

    Centralização das regras de negócio em services.py, quando necessário. 

    Separação entre views, serializers, models e permissions. 

    Utilização de transações atômicas para operações de estoque. 

    Utilização de select_related para otimização de consultas. 

    Testes automatizados para validar os comportamentos da API. 

    Processamento assíncrono com Celery e Redis.


👨‍💻 Autor 

Desenvolvido como projeto de prática e aprimoramento em Python, Django e Django REST Framework. 

André Arantes 

 
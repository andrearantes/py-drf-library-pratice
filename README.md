# py-drf-library-pratice
boas práticas utilizando drf em sistema para biblioteca 
📚 Library Management API 

API RESTful feito para gerenciamento de biblioteca, desenvolvida com Django e Django REST Framework. 

O projeto possibilita gerenciar livros, usuários, empréstimos e pagamentos, com autenticação JWT, controle de permissões, integração com Stripe, notificações via Telegram e processamento assíncrono com Celery. 

🚀 Tecnologias empregadas 

    Python 

    Django 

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

🏗️ Arquitetura do projeto 

O projeto utiliza uma arquitetura modular, separando as responsabilidades por domínio. 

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
│   ├── permissions.py 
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
 

📦 Aplicações 

1. Users 

Responsável pelo gerenciamento dos usuários. 

Funcionalidades: 

    Cadastro de usuários. 

    Autenticação por e-mail e senha. 

    Autenticação JWT. 

    Consulta e atualização do perfil. 

    Controle de acesso entre administradores e usuários. 

2. Books 

Responsável pelo gerenciamento dos livros. 

Funcionalidades: 

    Cadastro de livros. 

    Consulta de livros. 

    Atualização de informações. 

    Exclusão de livros. 

    Controle de estoque. 

    Definição de valores diários de empréstimo. 

3. Borrowings 

Responsável pelo gerenciamento dos empréstimos. 

Funcionalidades: 

    Criação de empréstimos. 

    Controle automático de estoque. 

    Devolução de livros. 

    Identificação de empréstimos ativos. 

    Identificação de empréstimos atrasados. 

    Filtros por usuário e situação do empréstimo. 

    Notificações assíncronas via Telegram. 

As regras de negócio são centralizadas em services.py, mantendo as views responsáveis pelo fluxo HTTP. 

4. Payments 

Responsável pelo gerenciamento dos pagamentos. 

Funcionalidades: 

    Consulta de pagamentos. 

    Criação de sessões de pagamento. 

    Integração com Stripe Checkout. 

    Confirmação de pagamentos. 

    Registro da data de pagamento. 

    Notificações de pagamento confirmado via Telegram. 

As operações de negócio e a integração com Stripe são centralizadas em services.py. 

🔐 Autenticação 

A API usa JWT através do pacote djangorestframework-simplejwt. 

Para obter um token: 

http 

POST /users/token/ 
 

Exemplo: 

json 

{ 
    "email": "user@example.com", 
    "password": "12345678" 
} 
 

Para acessar endpoints protegidos, envie o token: 

http 

Authorization: Bearer YOUR_ACCESS_TOKEN 
 

📖 Documentação da API 

A documentação é gerada usando drf-spectacular. 

Documentação 
	

Endpoint 

OpenAPI Schema 
	

/api/schema/ 

Swagger UI 
	

/api/docs/ 

ReDoc 
	

/api/redoc/ 

🔗 Endpoints principais 

Users 

Método 
	

Endpoint 
	

Descrição 

POST 
	

/users/ 
	

Cadastro 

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

http 

GET /borrowings/?is_active=true 
GET /borrowings/?is_active=false 
GET /borrowings/?user_id=1 
 

Administradores podem consultar empréstimos de outros usuários. 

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

Exemplo de criação de sessão: 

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
 

Configure também o settings.py para carregar SECRET_KEY e DEBUG dessas variáveis, evitando manter credenciais diretamente no código. 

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

O projeto utiliza Celery para executar tarefas assíncronas. 

É necessário iniciar o Redis antes dos workers. 

Iniciar worker: 

bash 

celery -A config worker -l info 
 

Iniciar Celery Beat: 

bash 

celery -A config beat -l info 
 

O Celery Beat permite agendar verificações periódicas de empréstimos atrasados. 

💳 Integração com Stripe 

A aplicação usa Stripe Checkout para processar pagamentos. 

Fluxo básico: 

    O usuário solicita uma sessão de pagamento. 

    A API cria uma sessão no Stripe. 

    O usuário é redirecionado para o checkout. 

    O pagamento é verificado. 

    O status do pagamento é atualizado. 

    Uma notificação é enviada pelo Telegram. 

Para produção, a confirmação deve utilizar Stripe Webhooks com validação de assinatura. 

🧪 Testes 

O projeto possui testes automatizados para verificar as principais funcionalidades da API. 

Executar todos os testes: 

bash 

python manage.py test 
 

Executar testes individuais: 

bash 

python manage.py test users 
 
python manage.py test books 
 
python manage.py test borrowings 
 
python manage.py test payments 
 

Verificar configurações: 

bash 

python manage.py check 
 

🔒 Segurança e permissões 

O projeto utiliza: 

    JWT para autenticação. 

    IsAuthenticated para endpoints protegidos. 

    AllowAny para cadastro e endpoints públicos. 

    Permissões específicas para administradores e proprietários. 

    Proteção de operações de empréstimo através de transações atômicas. 

    Variáveis de ambiente para credenciais e configurações sensíveis. 

🧹 Organização e boas práticas 

A arquitetura foi organizada para evitar duplicação de responsabilidades. 

Principais decisões: 

    Separação dos domínios em aplicações independentes. 

    Centralização das regras de negócio em services.py quando necessário. 

    Separação entre views, serializers, models e permissions. 

    Utilização de transações atômicas para operações de estoque e pagamentos. 

    Utilização de select_related para otimização de consultas. 

    Testes automatizados para validar os comportamentos da API. 

O antigo app library foi removido, pois suas responsabilidades foram distribuídas entre books, borrowings e payments. 

👨‍💻 Autor 

Desenvolvido como projeto de prática e aprimoramento em Python, Django e Django REST Framework. 

 
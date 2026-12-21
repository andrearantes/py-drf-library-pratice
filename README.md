# py-drf-library-pratice
boas práticas utilizando drf em sistema para biblioteca 
📚 Py DRF Library Practice 

API RESTful elaborado para gerenciamento de uma biblioteca, desenvolvida com Python, Django e Django REST Framework. 

O projeto tem como finalidade praticar conceitos de desenvolvimento de APIs REST, autenticação JWT, controle de permissões, gerenciamento de empréstimos, operações de pagamentos e execução de tarefas assíncronas. 

🚀 Funcionalidades 

👤 Usuários 

    Cadastro de usuários. 

    Autenticação usando JWT (JSON Web Token). 

    Atualização e consulta aos próprios dados. 

    Sistema de usuários baseado em e-mail, sem utilizar username. 

    Controle de acesso apenas para usuários autenticados e administradores. 

📖 Livros 

    Cadastro, consulta, atualização e exclusão de livros. 

    Gerenciamento de estoque. 

    Informações sobre título, autor, país, tipo de capa e taxa diária. 

    Permissão de leitura pública. 

    Operações de escrita restrita para administradores. 

📚 Empréstimos 

    Criação de empréstimos associados a usuários e livros. 

    Controle automático de estoque na retirada e devolução. 

    Consulta dos empréstimos do próprio usuário. 

    Administradores podem consultar empréstimos de todos os usuários. 

    Identificação de empréstimos ativos e atrasados. 

    Filtros por usuário e situação do empréstimo. 

    Controle de devolução de livros. 

    Proteção contra empréstimos sem estoque disponível. 

    Notificação de novos empréstimos via Telegram. 

💳 Pagamentos 

    Integração com Stripe Checkout. 

    Criação de sessões de pagamento. 

    Consulta de pagamentos. 

    Controle de pagamentos pendentes e realizados. 

    Suporte a pagamentos e multas. 

    Confirmação do pagamento através da API do Stripe. 

    Registro da data de pagamento. 

    Notificação via Telegram após a confirmação. 

⏰ Tarefas assíncronas 

    Integração com Celery e Redis. 

    Envio assíncrono de notificações. 

    Verificação diária de empréstimos atrasados. 

    Agendamento automático de tarefas utilizando Celery Beat. 

📑 Documentação 

    Documentação interativa com Swagger. 

    Documentação alternativa com ReDoc. 

    Geração automática do schema OpenAPI através do drf-spectacular. 

 

🛠️ Tecnologias empregadas 

Tecnologia 
	

Finalidade 

Python 
	

Linguagem principal 

Django 
	

Framework backend 

Django REST Framework 
	

Construção da API REST 

Simple JWT 
	

Autenticação JWT 

SQLite 
	

Banco de dados 

django-filter 
	

Filtragem de resultados 

drf-spectacular 
	

Documentação OpenAPI 

Stripe 
	

Processamento de pagamentos 

Celery 
	

Processamento de tarefas assíncronas 

Redis 
	

Broker de mensagens 

Telegram Bot API 
	

Envio de notificações 

python-dotenv 
	

Gerenciamento de variáveis de ambiente 

 

📂 Estrutura do projeto 

text 

py-drf-library-pratice/ 
│ 
├── config/ 
│   ├── settings.py 
│   ├── urls.py 
│   ├── celery.py 
│   ├── asgi.py 
│   └── wsgi.py 
│ 
├── users/ 
│   ├── models.py 
│   ├── serializers.py 
│   ├── views.py 
│   ├── permissions.py 
│   ├── urls.py 
│   └── tests.py 
│ 
├── books/ 
│   ├── models.py 
│   ├── serializers.py 
│   ├── views.py 
│   ├── permissions.py 
│   ├── urls.py 
│   └── tests.py 
│ 
├── borrowings/ 
│   ├── models.py 
│   ├── serializers.py 
│   ├── views.py 
│   ├── permissions.py 
│   ├── tasks.py 
│   ├── urls.py 
│   └── tests.py 
│ 
├── payments/ 
│   ├── models.py 
│   ├── serializers.py 
│   ├── views.py 
│   ├── permissions.py 
│   └── urls.py 
│ 
├── library/ 
│   └── ... 
│ 
├── manage.py 
├── requirements.txt 
├── .env 
├── .gitignore 
└── README.md 
 

 

⚙️ Instalação e configuração 

1. Clone o repositório 

bash 

git clone https://github.com/andrearantes/py-drf-library-pratice.git 
 
cd py-drf-library-pratice 
 

2. Crie um ambiente virtual 

bash 

python -m venv venv 
 

Ative o ambiente virtual: 

Windows: 

bash 

venv\Scripts\activate 
 

Linux / macOS: 

bash 

source venv/bin/activate 
 

3. Instale as dependências 

bash 

pip install -r requirements.txt 
 

4. Configure as variáveis de ambiente 

Crie um arquivo .env na raiz do projeto: 

env 

# Stripe 
STRIPE_SECRET_KEY=sk_test_sua_chave 
STRIPE_SUCCESS_URL=http://localhost:8000/payments/success/ 
STRIPE_CANCEL_URL=http://localhost:8000/payments/cancel/ 
 
# Telegram 
TELEGRAM_BOT_TOKEN=seu_token 
TELEGRAM_CHAT_ID=seu_chat_id 
 
# Celery 
CELERY_BROKER_URL=redis://localhost:6379/0 
 

Importante: Não compartilhe suas chaves secretas nem envie o arquivo .env para o GitHub. 

5. Execute as migrações 

bash 

python manage.py makemigrations 
python manage.py migrate 
 

6. Crie um superusuário 

bash 

python manage.py createsuperuser 
 

7. Execute o servidor 

bash 

python manage.py runserver 
 

A API estará disponível em: 

text 

http://127.0.0.1:8000/ 
 

 

🔐 Autenticação JWT 

O projeto utiliza o Simple JWT para autenticação. 

Para obter os tokens, envie uma requisição: 

POST /api/token/ 

json 

{ 
    "email": "usuario@email.com", 
    "password": "sua_senha" 
} 
 

Resposta: 

json 

{ 
    "refresh": "seu_refresh_token", 
    "access": "seu_access_token" 
} 
 

Para acessar endpoints protegidos, envie o token de acesso no cabeçalho: 

http 

Authorization: Bearer seu_access_token 
 

Renovação do token 

POST /api/token/refresh/ 

json 

{ 
    "refresh": "seu_refresh_token" 
} 
 

Verificação do token 

POST /api/token/verify/ 

json 

{ 
    "token": "seu_access_token" 
} 
 

Configurações: 

    Access Token: 40 minutos. 

    Refresh Token: 3 dias. 

    Rotação de Refresh Token habilitada. 

 

📡 Endpoints da API 

👤 Users 

Método 
	

Endpoint 
	

Descrição 

POST 
	

/users/ 
	

Cadastrar usuário 

GET 
	

/users/user/ 
	

Consultar perfil 

PUT 
	

/users/user/ 
	

Atualizar perfil 

PATCH 
	

/users/user/ 
	

Atualizar parcialmente o perfil 

POST 
	

/users/token/ 
	

Obter tokens JWT 

POST 
	

/users/token/refresh/ 
	

Renovar token 

📖 Books 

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
	

Atualizar parcialmente 

DELETE 
	

/books/{id}/ 
	

Excluir livro 

Permissões: 

    Consultas: públicas. 

    Criação, atualização e exclusão: somente administradores autenticados. 

📚 Borrowings 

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
 

Retorna apenas empréstimos ativos. 

http 

GET /borrowings/?is_active=false 
 

Retorna empréstimos devolvidos. 

Administradores também podem filtrar por usuário: 

http 

GET /borrowings/?user_id=1 
 

Regras de acesso: 

    Usuários visualizam somente seus próprios empréstimos. 

    Administradores podem visualizar todos os empréstimos. 

    Usuários podem devolver seus próprios livros. 

    Administradores podem gerenciar empréstimos de outros usuários. 

💳 Payments 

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
	

Retorno de pagamento cancelado 

Para criar uma sessão de pagamento: 

POST /payments/create-session/ 

json 

{ 
    "payment_id": 1 
} 
 

Resposta: 

json 

{ 
    "session_url": "https://checkout.stripe.com/...", 
    "session_id": "cs_test_..." 
} 
 

O usuário poderá acessar a URL retornada para realizar o pagamento através do Stripe Checkout. 

 

🔔 Notificações com Telegram 

O projeto utiliza a API de bots do Telegram para enviar notificações relacionadas às operações da biblioteca. 

Notificações implementadas: 

    Novo empréstimo realizado. 

    Empréstimos atrasados. 

    Confirmação de pagamento. 

    Ausência de empréstimos atrasados na verificação diária. 

As notificações de novos empréstimos são processadas assincronamente pelo Celery. 

Configuração do Celery 

O Redis é utilizado como broker de mensagens. 

Inicie o Redis e execute o worker: 

bash 

celery -A config worker -l info 
 

Para executar o agendador de tarefas: 

bash 

celery -A config beat -l info 
 

A tarefa de verificação de empréstimos atrasados está configurada para executar diariamente às 08:00, utilizando o fuso horário America/Sao_Paulo. 

 

📑 Documentação da API 

O projeto utiliza drf-spectacular para gerar a documentação OpenAPI. 

Com o servidor em execução, acesse: 

Documentação 
	

Endpoint 

Swagger UI 
	

/api/docs/ 

ReDoc 
	

/api/redoc/ 

OpenAPI Schema 
	

/api/schema/ 

O Swagger permite visualizar os endpoints, seus parâmetros, respostas e testar as requisições diretamente pela interface. 

 

🧪 Testes 

O projeto possui testes automatizados utilizando o sistema de testes do Django e o APIClient do Django REST Framework. 

Para executar todos os testes: 

bash 

python manage.py test 
 

Cenários testados 

Books 

    Listagem pública de livros. 

    Cadastro de livros por administradores. 

    Bloqueio de cadastro para usuários comuns. 

    Exclusão de livros por administradores. 

Borrowings 

    Criação de empréstimos com redução automática do estoque. 

    Bloqueio de empréstimos sem estoque. 

    Devolução com restauração do estoque. 

    Impedimento de devolução duplicada. 

    Restrição de acesso aos empréstimos de outros usuários. 

    Acesso administrativo aos empréstimos de todos os usuários. 

 

🔒 Regras de negócio e segurança 

    Autenticação baseada em JWT. 

    Controle de permissões por usuário e administrador. 

    Usuários não podem consultar empréstimos de terceiros. 

    Estoque atualizado automaticamente nas operações de empréstimo e devolução. 

    Utilização de transações atômicas para operações críticas. 

    Bloqueio de registros com select_for_update() para reduzir condições de corrida durante alterações no estoque. 

    Validação das datas de empréstimo e devolução. 

    Proteção contra devolução duplicada. 

    Controle de acesso aos pagamentos. 

    Confirmação do pagamento consultando o Stripe. 

 

🎯 Objetivos de aprendizado 

Este projeto foi desenvolvido como prática de backend com Django REST Framework, explorando conceitos importantes para construção de APIs profissionais: 

    Arquitetura baseada em aplicações Django. 

    Modelagem de relacionamentos entre entidades. 

    Serializers e validações customizadas. 

    ViewSets e GenericAPIView. 

    Custom Permissions. 

    Autenticação e autorização com JWT. 

    Filtros e paginação. 

    Transações atômicas e concorrência no banco de dados. 

    Integração com APIs externas. 

    Processamento assíncrono com Celery. 

    Agendamento de tarefas com Celery Beat. 

    Documentação automática com OpenAPI. 

    Testes automatizados de endpoints e regras de negócio. 

 

👨‍💻 Autor 

Desenvolvido como projeto de prática e evolução em desenvolvimento backend com Python, Django e Django REST Framework. 

Projeto: py-drf-library-pratice 

Objetivo: Construção de uma API REST para gerenciamento de bibliotecas, empréstimos e pagamentos. 

 
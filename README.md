# Talk Dev Code API

API REST para gerenciamento de um sistema de blog, desenvolvida com **Python**, **FastAPI** e **SQLAlchemy 2.0**. A aplicação permite o gerenciamento de usuários, publicações e comentários, incluindo autenticação, controle de permissões e recursos de pesquisa e paginação.

O projeto utiliza uma arquitetura modular, organizada em camadas e orientada à separação de responsabilidades, buscando manter o código organizado, coeso e de fácil manutenção.

---

## Funcionalidades

### Usuários e autenticação
- Cadastro e autenticação de usuários.
- Autenticação baseada em tokens JWT.
- Criptografia de senhas utilizando Bcrypt.
- Proteção de rotas que exigem autenticação.
- Controle de permissões por níveis de acesso:
  - **Administrador:** acesso administrativo.
  - **Moderador:** permissões de moderação.
  - **Usuário:** permissões relacionadas à própria conta e aos próprios conteúdos.

### Publicações
- Criação, consulta, atualização e exclusão de publicações.
- Associação de publicações aos seus respectivos autores.
- Pesquisa de publicações pelo título.
- Paginação de resultados utilizando parâmetros de limite e deslocamento (`limit` e `offset`).
- Controle de permissões para operações sobre publicações.

### Comentários
- Criação, consulta, atualização e exclusão de comentários.
- Associação de comentários às publicações e aos seus autores.
- Respostas a comentários, permitindo conversas encadeadas.
- Consulta de comentários por publicação.
- Controle de permissões para edição e exclusão.
- Paginação na consulta de comentários.

---

## Arquitetura e organização

O projeto adota uma arquitetura modular, separando as funcionalidades por domínios de negócio (`users`, `posts` e `comments`).

Cada módulo concentra os componentes responsáveis por sua funcionalidade, mantendo a separação entre as camadas de apresentação, regras de negócio e acesso aos dados.

### Decisões de arquitetura

1. **Arquitetura modular:** separação das funcionalidades em módulos independentes, facilitando a organização e a manutenção do código.

2. **Separação em camadas:** divisão das responsabilidades entre rotas, serviços, repositórios, modelos e schemas.

3. **Padrão Repository:** centralização das operações de acesso e consulta aos dados, evitando que as regras de negócio dependam diretamente da implementação das consultas.

4. **Padrão Unit of Work:** gerenciamento centralizado das sessões e transações com o banco de dados, permitindo controlar operações de commit e rollback.

5. **Schemas com Pydantic:** utilização de modelos específicos para validação dos dados de entrada e estruturação das respostas da API.

6. **Configuração centralizada:** gerenciamento das configurações da aplicação e das variáveis de ambiente por meio do Pydantic Settings.

---

## Estrutura do projeto

```text
blogdevcode/
├── app/
│   ├── api/
│   │   └── routes.py
│   │
│   ├── core/
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── datetime_utils.py
│   │   └── uow.py
│   │
│   └── modules/
│       ├── users/
│       │   ├── deps.py
│       │   ├── model.py
│       │   ├── repository.py
│       │   ├── roles.py
│       │   ├── router.py
│       │   ├── schemas.py
│       │   ├── security.py
│       │   └── service.py
│       │
│       ├── posts/
│       │   ├── deps.py
│       │   ├── model.py
│       │   ├── repository.py
│       │   ├── router.py
│       │   ├── schema.py
│       │   └── service.py
│       │
│       └── comments/
│           ├── deps.py
│           ├── model.py
│           ├── repository.py
│           ├── router.py
│           ├── schema.py
│           └── service.py
│
├── .env-example
├── run.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python | Linguagem de programação |
| FastAPI | Desenvolvimento da API REST |
| SQLAlchemy 2.0 | ORM e persistência de dados |
| SQLite | Banco de dados relacional |
| Pydantic | Validação e estruturação de dados |
| Pydantic Settings | Gerenciamento de configurações |
| PyJWT | Geração e validação de tokens JWT |
| Bcrypt | Hash de senhas |
| Uvicorn | Servidor ASGI |
| aiosqlite | Driver assíncrono para SQLite |

---

## Como executar o projeto

### Pré-requisitos

- Python 3.10 ou superior.
- Git.

### 1. Clonar o repositório

```bash
git clone <URL_DO_REPOSITORIO>
cd blogdevcode
```

### 2. Criar e ativar o ambiente virtual

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS:**

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto, utilizando o `.env-example` como referência.

Exemplo:

```env
JWT_SECRET_KEY=sua_chave_secreta
JWT_ALGORITHM=HS256
JWT_ACCESS_TOKEN_EXPIRE_MINUTES=30

HOST=localhost
PORT=8000

SQLALCHEMY_DATABASE_URL=sqlite+aiosqlite:///database.db

ENVIRONMENT=development
SQL_ECHO=False

CORS_ORIGINS=http://127.0.0.1:5500,http://localhost:5500
```

**Importante:** utilize uma chave secreta própria e segura para o JWT. Não compartilhe o arquivo `.env` nem envie suas credenciais ao repositório.

### 5. Executar a aplicação

```bash
python run.py
```

A API estará disponível em:

```text
http://localhost:8000
```

---

## Documentação da API

O projeto utiliza a documentação automática disponibilizada pelo FastAPI.

Após iniciar a aplicação, acesse:

- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

Os endpoints da API utilizam o prefixo:

```text
/api/v1
```

A documentação interativa permite consultar os endpoints, visualizar os schemas, verificar os parâmetros e realizar requisições.

---

## Banco de dados

O projeto utiliza SQLite com SQLAlchemy 2.0 e suporte a operações assíncronas por meio do `aiosqlite`.

A configuração do banco inclui:

- Integridade referencial por meio de chaves estrangeiras.
- Modo WAL (*Write-Ahead Logging*).
- Configuração de espera para operações concorrentes (`busy_timeout`).
- Gerenciamento de sessões assíncronas com `async_sessionmaker`.

As tabelas são criadas automaticamente durante a inicialização da aplicação, caso ainda não existam.

---

## Considerações finais

O Talk Dev Code API foi desenvolvido como um projeto prático de aprendizado em desenvolvimento Backend, com foco na construção de APIs REST, organização arquitetural, persistência de dados, autenticação e implementação de regras de negócio.

O projeto busca aplicar conceitos e padrões de desenvolvimento para melhorar a separação de responsabilidades, a manutenção e a organização do código.
# Talk Dev Code API

API REST para gerenciamento de um sistema de blog, desenvolvida com **Python**, **FastAPI** e **SQLAlchemy 2.0**. A aplicação permite o gerenciamento de usuários, publicações e comentários, incluindo autenticação, controle de permissões e recursos de pesquisa e paginação.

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
talkdevcode/
├── app/
│   ├── api/
│   │   ├── __init__.py
│   │   └── routes.py
│   │
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── datetime_utils.py
│   │   └── uow.py
│   │
│   └── modules/
│       ├── __init__.py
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

## Como executar o projeto

### Pré-requisitos

- Python 3.12 ou superior.
- pip
- Git.

### 1. Clonar o repositório

```bash
git clone https://github.com/ithaloDev/TalkDevCode.git
cd TalkDevCode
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

### 5. Executar a aplicação

```bash
python run.py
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

O Talk Dev Code API foi desenvolvido como um projeto prático de aprendizado em desenvolvimento Backend, com foco na construção de organização arquitetural, persistência de dados, autenticação e implementação de regras de negócio.

O projeto busca aplicar conceitos e padrões de desenvolvimento para melhorar a separação de responsabilidades, a manutenção e a organização do código.
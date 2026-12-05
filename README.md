# 📚 DevLibrary

**DevLibrary** é uma API REST desenvolvida com Python e FastAPI para gerenciamento de bibliotecas pessoais. O projeto permite cadastrar, consultar e organizar livros, além de oferecer funcionalidades de gerenciamento de usuários e autenticação.

O desenvolvimento tem como foco boas práticas de programação, organização de código, segurança e construção de APIs REST.

## 🚀 Tecnologias utilizadas

- **Python** — Linguagem principal.
- **FastAPI** — Framework para desenvolvimento da API.
- **SQLAlchemy** — ORM para comunicação com o banco de dados.
- **Pydantic Settings** — Gerenciamento de configurações.
- **PyJWT** — Autenticação com tokens JWT.
- **Pwdlib + Argon2** — Hash seguro de senhas.
- **Alembic** — Gerenciamento de migrações.
- **Pytest** — Testes automatizados.
- **Pytest-Cov** — Cobertura de testes.
- **Ruff** — Análise e formatação de código.
- **Taskipy** — Automação de tarefas.

## ⚙️ Funcionalidades

### 👤 Usuários e autenticação

- Cadastro de usuários.
- Autenticação utilizando JWT.
- Hash de senhas com Argon2.
- Proteção de rotas.
- Consulta e gerenciamento de usuários.
- Controle de permissões.

### 📖 Gerenciamento de livros

- Cadastro de livros.
- Consulta de livro por ID.
- Listagem de todos os livros.
- Exclusão de livros.
- Verificação de livros duplicados.
- Validação de dados utilizando Pydantic.

### 💎 Funcionalidades planejadas

- Atualização de informações dos livros.
- Sistema de assinatura Premium.
- Integração com gateway de pagamento.
- Estatísticas de leitura.
- Metas e histórico de leitura.
- Recursos exclusivos para assinantes.

## 📡 Endpoints

### Books

| Método | Endpoint | Descrição |
|---|---|---|
| POST | `/books/` | Cadastrar um livro |
| GET | `/books/` | Listar todos os livros |
| GET | `/books/{book_id}` | Consultar livro por ID |
| DELETE | `/books/{book_id}` | Excluir um livro |

### Users

| Método | Endpoint | Descrição |
|---|---|---|
| POST | `/users/` | Cadastrar usuário |
| GET | `/users/` | Listar usuários |
| GET | `/users/{user_id}` | Consultar usuário |
| PUT | `/users/{user_id}` | Atualizar usuário |
| DELETE | `/users/{user_id}` | Excluir usuário |

*Os endpoints de usuários devem ser ajustados conforme as rotas efetivamente implementadas.*

## 📦 Instalação

### Pré-requisitos

- Python 3.12 ou superior.
- Poetry.
- Git.

### 1. Clone o repositório

```bash
git clone URL_DO_REPOSITORIO
```

### 2. Entre na pasta do projeto

```bash
cd devlibrary
```

### 3. Instale as dependências

```bash
poetry install --with dev
```

### 4. Configure as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto:

```env
DATABASE_URL="sqlite:///./devlibrary.db"
SECRET_KEY="sua-chave-secreta"
ALGORITHM="HS256"
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

Não compartilhe seu arquivo `.env` nem envie suas chaves secretas ao GitHub.

### 5. Execute a aplicação

```bash
poetry run task run
```

## 📚 Documentação da API

Com a aplicação em execução, acesse:

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

## 🧪 Testes

Execute os testes automatizados:

```bash
poetry run task test
```

Gere e visualize o relatório de cobertura:

```bash
open htmlcov/index.html
```

## 🛠️ Comandos disponíveis

| Comando | Descrição |
|---|---|
| `poetry run task run` | Executa a aplicação |
| `poetry run task test` | Executa os testes |
| `poetry run task lint` | Verifica problemas no código |
| `poetry run task format` | Formata o código |

## 📁 Estrutura do projeto

```text
devlibrary/
├── src/
│   └── fast_zero/
│       ├── __init__.py
│       ├── app.py
│       ├── database.py
│       ├── models.py
│       ├── schemas.py
│       ├── security.py
│       └── routers/
│           ├── auth.py
│           ├── users.py
│           └── books.py
├── tests/
├── .env
├── .gitignore
├── poetry.lock
├── pyproject.toml
└── README.md
```

## 🎯 Objetivo do projeto

O DevLibrary é um projeto de aprendizado e desenvolvimento prático, voltado ao aprofundamento de conhecimentos em Back-End com Python.

A proposta é evoluir a aplicação continuamente, explorando autenticação, persistência de dados, relacionamentos entre entidades, testes automatizados, arquitetura de APIs e integração com serviços externos.

---

**Desenvolvido com Python e FastAPI.**

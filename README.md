# CRUD FastAPI e SQL Alchemy

> **Aviso**: Este projeto é um estudo pessoal para aprendizado de FastAPI e SQLAlchemy. Não se trata de uma ferramenta pronta para uso em produção.

API de cursos construída com FastAPI e SQLAlchemy, utilizando PostgreSQL como banco de dados.

## Tecnologias

- **FastAPI**: Framework web moderno e rápido para construir APIs
- **SQLAlchemy**: ORM para Python
- **PostgreSQL**: Banco de dados relacional
- **Pydantic**: Validação de dados e configurações
- **Uvicorn**: Servidor ASGI para FastAPI

## Pré-requisitos

- Python 3.14.5
- PostgreSQL instalado e configurado
- pyenv (opcional, para gerenciar versões do Python)

## Configuração do Ambiente

### 1. Definir versão do Python

```powershell
pyenv local 3.14.5
```

### 2. Criar ambiente virtual

```powershell
python -m venv venv
```

### 3. Ativar ambiente virtual

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Instalar dependências

```powershell
pip install -r requirements.txt
```

Ou instalar manualmente:

```powershell
pip install fastapi uvicorn sqlalchemy psycopg2-binary asyncpg pydantic-settings
```

### 5. Configurar banco de dados

Edite o arquivo `core/configs.py` e atualize a URL de conexão do PostgreSQL:

```python
DB_URL: str = "postgresql+asyncpg://usuario:senha@localhost:5432/nome_banco"
```

**Nota**: Se a senha contiver caracteres especiais como `@`, use URL encoding (ex: `@` → `%40`).

### 6. Criar tabelas no banco de dados

```powershell
python criar_tabelas.py
```

## Executar a Aplicação

### Usando Make

```powershell
make dev
```

### Manualmente

```powershell
uvicorn main:app --reload
```

A API estará disponível em `http://127.0.0.1:8000`

## Endpoints

### Cursos

- `POST /api/v1/cursos/` - Criar novo curso
- `GET /api/v1/cursos/` - Listar todos os cursos
- `GET /api/v1/cursos/{id}` - Buscar curso por ID
- `PUT /api/v1/cursos/{id}` - Atualizar curso
- `DELETE /api/v1/cursos/{id}` - Deletar curso

## Documentação da API

Após iniciar a aplicação, acesse:

- **Swagger UI**: `http://127.0.0.1:8000/docs`
- **ReDoc**: `http://127.0.0.1:8000/redoc`

## Estrutura do Projeto

```
secao04/
├── api/
│   └── v1/
│       ├── api.py
│       └── endpoints/
│           └── curso.py
├── core/
│   ├── configs.py
│   └── deps.py
├── models/
│   └── curso_model.py
├── schemas/
│   └── curso_schema.py
├── main.py
├── criar_tabelas.py
├── makefile
├── requirements.txt
└── README.md
```

## Observações

- O projeto usa Pydantic v2, por isso `BaseSettings` foi movido para `pydantic-settings`
- Em schemas Pydantic v2, use `from_attributes = True` em vez de `orm_mode = True`
- Atributos de classe que não são campos do modelo devem usar `ClassVar` do typing

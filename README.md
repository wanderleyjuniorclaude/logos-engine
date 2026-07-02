# Logos Engine

Logos Engine is the backend monorepo foundation for Logos AI. It is prepared for a clean, modern Python service architecture using FastAPI, PostgreSQL, Pydantic v2, uv, Ruff, Black, MyPy, Pytest, and pre-commit.

This repository intentionally does not include business rules yet. Its purpose is to provide a stable base for future domain modeling and application features.

## Principles

- Clean Architecture boundaries between domain, application, infrastructure, and interfaces.
- Domain Driven Design as the default modeling approach.
- Tooling-first development with formatting, linting, type checking, tests, and commit hooks.
- Explicit configuration through environment variables.
- Scalable monorepo layout for apps, reusable packages, documentation, specifications, and knowledge assets.

## Requirements

- Python 3.13
- uv
- PostgreSQL

## Getting Started

```bash
uv sync --all-groups
cp .env.example .env
uv run uvicorn logos_api.main:app --app-dir apps/api/src --reload
```

The API exposes a technical health endpoint at:

```text
GET /health
```

## Common Commands

```bash
make install
make run
make lint
make format
make typecheck
make test
make check
make pre-commit
```

## Repository Layout

```text
logos-engine/
  apps/
    api/
      src/logos_api/
        application/
        domain/
        infrastructure/
        interfaces/
  packages/
    shared/
      src/logos_shared/
  docs/
  specs/
  knowledge/
  tests/
```

## Architecture

The initial API app is separated into these layers:

- `domain`: enterprise concepts, entities, value objects, aggregates, and domain services.
- `application`: use cases, commands, queries, ports, and orchestration.
- `infrastructure`: external adapters such as PostgreSQL, queues, file systems, and third-party clients.
- `interfaces`: delivery mechanisms such as HTTP routes, CLI entry points, or event consumers.

Dependencies should point inward. Interfaces and infrastructure may depend on application and domain code. Domain code should remain independent from frameworks, databases, and transport protocols.

## First Functional Pipeline

The first application pipeline validates orchestration without external AI providers:

```text
Project
  -> Maestro
  -> DevotionalWorkflow
  -> Exegeta
  -> Author
  -> Editor
  -> WorkflowResult
```

Example:

```python
from logos_api.application import Maestro
from logos_api.domain import Audience, Passage, Project

project = Project(
    title="Esperanca no caminho",
    passage=Passage(book="Salmos", chapter=23, verse_start=1, verse_end=3),
    audience=Audience.ADULTS,
)

result = Maestro().execute(project)

assert result.success
assert result.content != ""
```

`Exegeta`, `Author`, and `Editor` currently return stubbed data. This keeps the architecture testable while postponing OpenAI integration and business rules.

## Quality Gates

The project is configured with:

- Ruff for fast linting and import ordering.
- Ruff formatter and Black for consistent formatting.
- MyPy in strict mode for static typing.
- Pytest for automated tests.
- pre-commit for local checks before commits.

Install hooks with:

```bash
uv run pre-commit install
```

## Configuration

Runtime settings are read with Pydantic Settings from environment variables prefixed with `LOGOS_`.

See `.env.example` for the expected local variables.

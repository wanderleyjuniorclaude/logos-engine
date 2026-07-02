# Architecture

Logos Engine starts with a Clean Architecture layout adapted for Domain Driven Design.

## Dependency Direction

Code dependencies should move from the outside toward the center:

```text
interfaces -> application -> domain
infrastructure -> application -> domain
```

The domain layer must not depend on FastAPI, PostgreSQL, Pydantic settings, or any delivery mechanism.

## Layers

### Domain

Reserved for entities, value objects, aggregates, domain services, repository contracts when appropriate, and domain events.

### Application

Reserved for use cases, command/query handlers, ports, transaction boundaries, and orchestration.

### Infrastructure

Reserved for concrete adapters such as PostgreSQL repositories, external APIs, queues, caches, and file storage.

### Interfaces

Reserved for FastAPI routers, request/response DTOs, CLI commands, event consumers, and other delivery adapters.

## Current Scope

The repository currently contains only technical scaffolding and a health endpoint. Business rules will be introduced later through explicit domain modeling.

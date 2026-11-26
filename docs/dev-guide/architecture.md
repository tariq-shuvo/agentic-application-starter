# Architecture & Design Patterns

## Overview
This project follows an agentic development workflow orchestrated by the **Team Leader** agent with dedicated `dev-backend` and `dev-frontend` subagents.

## Design Patterns
- **Layered / Clean Architecture**: Separates transport/UI, domain/service logic, and persistence.
- **Repository & Adapter Pattern**: Decouples databases, caches, and external APIs from domain code.
- **Strategy Pattern**: Encapsulates interchangeable business rules and algorithms.
- **Factory & Dependency Injection**: Centralizes instance creation and improves testability.
- **Event / Queue Pattern**: Handles asynchronous or heavy background tasks cleanly.
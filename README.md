# Agentic Application Development Template

Reusable agentic loop structure powered by **Claude Code** (`CLAUDE.md`, skills, and subagents), **MkDocs**, **Docker**, and **GitHub Actions CI/CD** for deployment to an **Ubuntu** server.

## Key Capabilities
- **Team Leader & Subagents**: Main agent acts as Team Leader; `dev-backend` and `dev-frontend` implement features while `test-debugger`, `security-auditor`, and `docs-updater` handle quality, security, and documentation.
- **Reusable Skills**: Coding conventions, performance/memory optimization, security checks, and MkDocs standards live in `.claude/skills/`.
- **Documentation**: User guides and developer documentation live in `docs/` and build with `mkdocs build --strict`.
- **Containerized CI/CD**: Automated lint, tests, docs build, Docker image build/push, and SSH deployment to Ubuntu on `main`.

## Quick Start (Demonstration)
```bash
# Copy example environment file and update values locally
cp .env.example .env

# Run tests and verify documentation build
pytest -v
mkdocs build --strict

# Start local containers
docker compose up -d --build
---
name: mkdocs-style
description: Maintain clear developer and end-user documentation in MkDocs with strict build compliance.
---

# MkDocs Documentation Standard

## Structure & Audience Separation
- **User Guide (`docs/user-guide/`)**: Task-oriented guides, onboarding, core workflows, configuration basics, and troubleshooting for end users.
- **Developer Guide (`docs/dev-guide/`)**: System architecture, design patterns, tech stack setup, API/module contracts, testing, and Docker/Ubuntu deployment.
- Keep navigation in `mkdocs.yml` aligned with existing markdown files so `mkdocs build --strict` passes with zero warnings.
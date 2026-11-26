---
name: security-checklist
description: Check authentication, authorization, input validation, injection risks, and secret hygiene.
---

# Security Checklist

## Mandatory Checks
- Never hardcode API keys, tokens, passwords, or credentials; read them from environment variables.
- Sanitize and validate all external inputs (API payloads, forms, query params, webhooks, file uploads).
- Prevent SQL/NoSQL/command/XSS/SSRF injections through parameterized queries, escaping, and allowlists.
- Enforce authentication and authorization checks on protected routes and resources.
- Check dependency advisories and ensure Docker containers run as a non-root user.
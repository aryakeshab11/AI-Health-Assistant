# Production Hardening Guide

This document covers the minimum hardening steps required for a production deployment of AI-Health-Coach. These controls are intended to reduce attack surface, limit abuse, and improve resilience.

Scope
- Backend/API runtime
- Database and storage
- Authentication and authorization
- Network exposure
- Observability and logging
- CI/CD and secrets management

1) Environment and secrets
- Never commit secrets, tokens, or API keys to Git.
- Use repository or deployment secrets management: GitHub Environments, AWS Secrets Manager, Azure Key Vault, or similar.
- Keep separate values for development, staging, and production.
- Rotate keys and tokens regularly.
- Use a strong, unique secret for SECRET_KEY and JWT/session signing.

2) Runtime isolation
- Run the web service as a non-root user inside containers.
- Do not run privileged containers.
- Mount only required data volumes (never the full host root filesystem).
- Remove or disable unnecessary packages and system services.
- Drop Linux capabilities you do not need.

3) Network exposure
- Bind services only to the required interfaces.
- Restrict access with firewall rules and private network segmentation.
- Put the app behind HTTPS/TLS termination (reverse proxy or load balancer).
- Disable direct database access from the public internet.
- Restrict outbound requests to known good destinations where possible.
- Keep the honeypot lab in a separate network with no route to production.

4) Authentication and authorization
- Enforce authentication for all user-facing features that should be protected.
- Require strong password policy and MFA where possible.
- Use account-level authorization for premium access and admin actions.
- Validate all user input and reject malformed requests before processing.
- Keep session keys and tokens out of logs.

5) Payment and premium access
- Use Stripe Checkout or equivalent hosted flow to avoid handling raw card data.
- Validate Stripe webhooks using the signing secret.
- Store only minimal payment metadata needed to support the subscription/license lifecycle.
- Do not log raw payment data or card identifiers.
- Keep no-refund terms visible before checkout.

6) Data handling and privacy
- Only store user data needed to provide the service.
- Avoid storing raw PDF uploads, secrets, or personal data unless required.
- Use encryption at rest for database storage and object storage.
- Log minimally; do not store raw access tokens or session cookies.
- Review data retention policies for logs, embeddings, and user-generated content.

7) Application security
- Keep dependencies pinned or reviewed.
- Run pip-audit and bandit in CI.
- Run a secret scan in CI (gitleaks) and on a schedule.
- Use robust validation for file uploads, form data, and API input.
- Use rate limiting for public endpoints.
- Keep an allowlist of safe origins and headers for CORS.

8) Infrastructure and recoverability
- Deploy with at least two instances for redundancy if you can afford it.
- Use a managed database with backups and recovery testing.
- Keep snapshots / backups encrypted.
- Create an incident response plan with escalation instructions.
- Maintain playbooks for compromise scenarios, credential rotation, and host isolation.

9) Monitoring and observability
- Capture request IDs, user IDs (if applicable), and response status codes.
- Monitor CPU, memory, disk, DB latency, and OpenAI API cost/usage.
- Alert on unexpected spikes in traffic, authentication failures, or malformed requests.
- Use Sentry or equivalent error tracking and alerting.

10) Secure release and review process
- Protect main branch.
- Require signed commits for merge candidates.
- Require PR review and passing CI before merge.
- Include dependency scanning, vulnerability checking, and a hold on dangerous changes.

11) Hardening checklist
- [ ] Secrets are stored in a secret manager, not committed to code.
- [ ] App runs as non-root user.
- [ ] HTTPS enabled and TLS enforced.
- [ ] Database and storage are not public.
- [ ] Stripe webhooks are validated.
- [ ] CI runs ruff, mypy, pytest, pip-audit, bandit, and gitleaks.
- [ ] Branch protection enabled.
- [ ] Monitoring and alerting enabled.
- [ ] Backup and restore tested.
- [ ] Honeypot / sinkhole lab exists for testing only and is isolated.
- [ ] Security testing is done only in an authorized lab.


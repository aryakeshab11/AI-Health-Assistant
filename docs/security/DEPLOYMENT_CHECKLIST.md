# Deployment Checklist for Beta / Production

This is a practical deployment checklist for AI-Health-Coach before it is considered safe for broad use.

Core checklist
- [ ] Environment variables are specified and secrets are stored outside Git.
- [ ] .env.example is reviewed and matches the deployment environment.
- [ ] DB URL is configured for the target environment and credentials are secret.
- [ ] HTTPS/TLS is enabled for the service and any admin pages.
- [ ] App runs as a non-root user in the container.
- [ ] Reverse proxy or load balancer configured correctly.
- [ ] CPU/memory limits are set for containers.
- [ ] Network firewall rules restrict inbound access to the required ports only.
- [ ] Database is not publicly reachable.
- [ ] OpenAI API key and Kaggle credentials are set in deployment secrets, not code.
- [ ] Stripe keys are set in the deployment environment and test-mode is used until verified.
- [ ] Webhook endpoint is configured and validated with Stripe signatures.
- [ ] Payment and trial policy is displayed clearly to users before purchase.
- [ ] Logging is enabled and structured.
- [ ] Sentry or error tracking is configured.
- [ ] CI checks are passing on main.
- [ ] Branch protection is enabled.
- [ ] Signed commits are required for the protected branch.
- [ ] gitleaks scan passes or exceptions are documented and approved.
- [ ] pip-audit and bandit checks pass or are tracked with mitigations.
- [ ] Health endpoint works in the target environment.
- [ ] App can start, index sample data, and answer a basic health/trust query.
- [ ] All critical API endpoints return expected status codes.
- [ ] Backup / restore process is tested.
- [ ] Incident response and warning channels are ready.
- [ ] Honeypot and DNS sinkhole lab is isolated from production.
- [ ] Security testing is performed only under signed ROE in authorized lab infrastructure.

Beta launch checklist
- [ ] Closed beta is approved by stakeholders.
- [ ] A limited allowlist of users or accounts is configured.
- [ ] One or two support contacts are assigned.
- [ ] A log review cadence is assigned daily or twice weekly.
- [ ] Spending alerts are enabled for LLM/API usage.
- [ ] Trial expiry and license notifications are tested.
- [ ] Customer support docs are available and up to date.
- [ ] Privacy, security, and terms-of-service pages are published and linked.

Production launch checklist
- [ ] Monitoring is fully active.
- [ ] All high-severity findings are remediated or accepted with documented risk.
- [ ] Release notes are published.
- [ ] Rollback plan is documented and tested.
- [ ] Cost controls and quotas are enabled.
- [ ] User communication plan is ready.
- [ ] There is a named incident lead and escalation path.


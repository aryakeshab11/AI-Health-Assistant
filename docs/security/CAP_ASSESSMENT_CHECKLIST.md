# AI Health Coach Application CAP Assessment Checklist

This checklist is scoped to the overall application, not only notebooks or experimental analysis. It is intended to support an internal application CAP review for AI Health Coach.

## 1. Application scope and boundary
- [ ] Application purpose and business scope are documented.
- [ ] In-scope applications, services, and dependencies are identified.
- [ ] External integrations and third-party providers are listed.
- [ ] Data types and data classification are identified.
- [ ] User roles and role boundaries are documented.
- [ ] System boundaries between frontend, backend, database, and external services are defined.

## 2. Architecture and operational review
- [ ] Frontend architecture is documented.
- [ ] Backend architecture is documented.
- [ ] Database and persistence model are documented.
- [ ] External model/provider connectivity is documented.
- [ ] Payment and quota flow is documented.
- [ ] Monitoring and observability strategy is documented.
- [ ] Incident response path is defined.
- [ ] Production-hardening checklist is reviewed and signed off.

## 3. Identity and access management
- [ ] User identity model is documented.
- [ ] RBAC matrix is defined.
- [ ] ABAC conditions are defined where needed.
- [ ] MFA requirement is defined for privileged actions.
- [ ] Device compliance requirement is defined for sensitive access.
- [ ] Support access and admin access boundaries are mapped.
- [ ] Account lifecycle and role changes are documented.

## 4. Data governance and privacy
- [ ] Data classification is documented.
- [ ] Data retention policy is documented.
- [ ] Sensitive health data handling guidance is documented.
- [ ] Data minimization practices are reviewed.
- [ ] Consent or notice requirements are reviewed.
- [ ] Encryption at rest and in transit are required and verified.
- [ ] Logging of sensitive data is restricted.

## 5. AI and model governance
- [ ] Model ownership is identified.
- [ ] Model purpose, scope, and limits are documented.
- [ ] Training data source is documented.
- [ ] Validation evidence is recorded.
- [ ] Safety triage logic is documented.
- [ ] Model fallback and fail-safe behavior is documented.
- [ ] Output review and risk controls are documented.

## 6. Security controls and implementation evidence
- [ ] Secrets are not committed to source control.
- [ ] Secret management is defined for deployment.
- [ ] CI secret scanning is active.
- [ ] Dependency scanning is active.
- [ ] Branch protection is active.
- [ ] Signed commits are required.
- [ ] Application logs are structured and retained.
- [ ] API rate limiting or abuse controls are defined.
- [ ] Input validation is reviewed.
- [ ] CORS and network exposure are reviewed.

## 7. Deployment and production readiness
- [ ] Deployment checklist is completed.
- [ ] Production hardening guide is reviewed.
- [ ] TLS and HTTPS enforcement are in place.
- [ ] Database is not publicly exposed.
- [ ] Container runtime is hardened.
- [ ] Monitoring and alerting are enabled.
- [ ] Recovery and rollback plan are documented.
- [ ] Incident lead and escalation path are assigned.

## 8. CAP evidence register
- [ ] Evidence artifact list is maintained.
- [ ] Artifact owner is recorded.
- [ ] Artifact date and version are recorded.
- [ ] Evidence is linked to project review and control mapping.
- [ ] Gaps and exceptions are documented with owners and dates.
- [ ] Follow-up actions are tracked to closure.

## 9. Overall CAP status
- [ ] Project has sufficient evidence for a review baseline.
- [ ] High-risk gaps are identified and assigned.
- [ ] Remaining control work is documented.
- [ ] Production readiness decision is recorded.

Status recommendation: This checklist should be completed as a project-level CAP evidence register before final production assessment signoff.

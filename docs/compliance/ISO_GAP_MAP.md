# AI Health Coach — Initial ISO Management-System Gap Map

**Review type:** Preliminary, repository-based gap mapping to support planning. This is not a conformity assessment, certification decision, legal opinion, or statement that any control is implemented or effective. The ISO standards are copyrighted; this document uses high-level themes only. Use the applicable official editions and a qualified auditor/consultant to establish requirements, scope, and evidence.

**Standards in scope for planning**
- ISO/IEC 27001:2022 — Information Security Management System (ISMS)
- ISO/IEC 20000-1:2018 — Service Management System (SMS)
- ISO 22301:2019 — Business Continuity Management System (BCMS)

**Status key**
- **Documented:** repository contains relevant policy, checklist, or design material; operational implementation is not thereby proven.
- **Partial / verify:** some relevant source or documentation exists, but scope, implementation, or operation needs evidence.
- **Not evidenced:** the reviewed repository artifacts do not establish this management-system element.
- **Not assessed:** requires organization-level, deployment, personnel, or supplier evidence outside the repository.

## Executive view

The repository provides useful engineering and security foundations: application source, deployment and hardening guidance, an incident-response runbook, CI/security workflow files, ML training/evaluation code, and a project-level CAP checklist. This is a starting point for an integrated management-system program, not evidence of ISO conformity.

A key distinction: the three standards assess organizational management systems and their defined scope. A code repository alone cannot demonstrate leadership commitment, organizational context, risk treatment, competence, service performance, continuity arrangements, internal audits, management review, or continual improvement.

## 1. ISO/IEC 27001:2022 — initial ISMS gap map

| Theme (high level) | Repository evidence observed | Preliminary status | Evidence / work needed | Suggested owner |
| --- | --- | --- | --- | --- |
| ISMS scope, context, interested parties | README, application architecture, security and deployment documents | Partial / verify | Define the organization or business-unit ISMS scope, boundaries, dependencies, interested parties, and applicable obligations; obtain approval. | Leadership / security lead |
| Leadership, policy, roles | Security hardening and operational security documentation | Documented intent; governance not verified | Approve policy, assign accountable roles and authority, show resourcing and management oversight. | Leadership |
| Information-security risk assessment and treatment | Security docs, deployment checklist, Sigma-rule directory | Partial / verify | Maintain a current, approved risk methodology, risk register, treatment plan, residual-risk acceptance, and Statement of Applicability against the official standard. | ISMS owner |
| Asset, data, and supplier inventory | Repository shows app, database, external LLM/payment integrations, datasets and indexing | Partial / verify | Inventory information assets, data classifications, owners, flows, hosting, subprocessors, and supplier risks; verify health-data classification and applicable obligations. | Data owner / procurement / security |
| Access control and identity | Hardening guidance and prior RBAC/ABAC design discussion; reviewed FastAPI entrypoint exposes chat/QA routes without an evident auth dependency | Gap / high-priority verification | Define and implement identity, least privilege, privileged access, joiner/mover/leaver, MFA where required, access reviews, and tests for protected endpoints. | IAM / application engineering |
| Secure development and change | CI workflows and hardening guide; workflow operation and branch rules not independently verified | Partial / verify | Capture active branch protections, reviews, CI results, secure design/testing, vulnerability handling, release approvals, and change records. | Engineering / DevSecOps |
| Cryptography and communications | Hardening guide; compose/deployment files reviewed | Partial / high-priority verify | Verify TLS in deployed environments, key management, encryption at rest/in transit, allowed network paths, CORS configuration, and database isolation. | Infrastructure / security |
| Logging, monitoring, incident response | IR runbook and monitoring guidance; operational telemetry not verified | Documented / partial | Define security events, protected log storage, retention, alert ownership, incident records, exercise results, and lessons learned. Avoid logging sensitive health data or secrets. | Security operations |
| Supplier and cloud security | External LLM, Stripe, database/container dependencies visible in source/docs | Not assessed | Record supplier due diligence, contractual security/privacy terms, service dependencies, shared-responsibility boundaries, and reassessment cadence. | Procurement / security |
| Performance evaluation and improvement | Checklist and CI files exist | Not evidenced as a functioning ISMS cycle | Establish metrics, internal audit program, management review, nonconformity/corrective-action tracking, and continual-improvement evidence. | ISMS owner / leadership |

## 2. ISO/IEC 20000-1:2018 — initial SMS gap map

| Theme (high level) | Repository evidence observed | Preliminary status | Evidence / work needed | Suggested owner |
| --- | --- | --- | --- | --- |
| Service definition and SMS scope | README, backend docs, frontend/backend code, deployment guidance | Partial / verify | Define the customer-facing service, service boundaries, service catalogue, service owner, users, dependencies, and SMS scope. | Product / service owner |
| Service planning and objectives | Deployment and production checklists; no approved service objectives reviewed | Not evidenced | Set measurable service objectives, capacity/availability expectations, service risks, budget, roles, and plans. | Service owner / SRE |
| Service portfolio and relationship management | Support docs and payment/trial flow references | Partial / verify | Document service commitments, customer communications, service requests, complaints, supplier interfaces, and service agreements as applicable. | Product / support |
| Incident and service request management | IR runbook; application support guidance | Partial | Separate security incidents from service incidents/requests where needed; define intake, priority, ownership, escalation, communication, closure, and records. | Support / operations |
| Service level, availability, capacity, continuity | Deployment checklist includes monitoring and recovery items; no verified service reports | Not evidenced / verify | Define service targets and measurement; capture availability, capacity, performance, and continuity results; report and review against objectives. | SRE / service owner |
| Change, release, and deployment management | CI workflows, deployment checklist, Docker files | Partial / verify | Show approved change/release process, risk assessment, test results, deployment authorization, rollback, and post-deployment review. | Engineering / release manager |
| Configuration and asset management | Repository and deployment artifacts; no verified service configuration register | Partial | Maintain controlled service configuration/asset records and dependencies; verify production baselines and changes. | Configuration manager |
| Supplier management | External service integrations and dependencies visible | Not assessed | Identify suppliers and underpinning services; document service requirements, performance/security review, contacts, and issue escalation. | Procurement / service owner |
| Measurement, review, and improvement | CI/checklists exist | Not evidenced as an SMS cycle | Define service KPIs, review service reports, conduct internal audits/management reviews as scoped, and track corrective actions. | SMS owner |

## 3. ISO 22301:2019 — initial BCMS gap map

| Theme (high level) | Repository evidence observed | Preliminary status | Evidence / work needed | Suggested owner |
| --- | --- | --- | --- | --- |
| BCMS scope, context, leadership | Deployment checklist, production hardening guide, IR runbook | Partial / verify | Define BCMS scope and leadership accountability; identify critical products/services, stakeholders, and continuity obligations. | Leadership / continuity owner |
| Business impact analysis and continuity risk assessment | No approved BIA or continuity risk assessment reviewed | Not evidenced | Conduct and approve BIA; identify prioritized activities, dependencies, impacts over time, recovery priorities, and continuity risks. | Business owner / continuity lead |
| Continuity strategies and solutions | Deployment/recovery guidance and Docker Compose | Partial / verify | Decide and document strategies for hosting, database, data, LLM/provider, payment, staffing, and communications disruptions. | SRE / product / continuity lead |
| Business continuity plans and procedures | IR runbook and deployment checklist | Partial; not equivalent to a BC plan | Create and approve actionable continuity plans, activation criteria, roles, contact paths, workarounds, restoration steps, and user communications. | Continuity lead / operations |
| Incident response and crisis communications | IR runbook; production warning channels mentioned in checklist | Documented / partial | Align incident response, crisis management, escalation, and communications; validate contacts and decision authority. | Security / communications |
| Exercises and testing | No exercise or recovery-test records reviewed | Not evidenced | Perform and record exercises, backup restoration, failover/provider outage scenarios, plan evaluation, and corrective actions. | SRE / continuity lead |
| Recovery objectives and capability | Checklist asks for backup/restore and rollback; no tested RTO/RPO evidence reviewed | Not evidenced / verify | Approve recovery time/data-loss objectives based on BIA and prove recovery capability with test records. | Business owner / SRE |
| Performance evaluation and improvement | No BCMS audit or management-review evidence reviewed | Not evidenced | Establish exercise/test measurement, internal audit, management review, nonconformity, corrective-action, and improvement records. | BCMS owner / leadership |

## Cross-standard observations and immediate priorities

1. **Establish organizational scope first.** Confirm which organization, service, locations, people, suppliers, information, and environments are within scope. The three standards are not certifications of an isolated codebase.
2. **Create one controlled evidence register.** Track evidence ID, standard/theme, artifact or system record, scope, owner, collection date, reviewer, result, retention location, and linked corrective action. Keep sensitive evidence out of public/source repositories.
3. **Validate security implementation in the deployed environment.** The reviewed API entrypoint did not show an authentication dependency for the chat/QA routes. The reviewed Compose file exposes PostgreSQL with static development credentials and a host port, and the API entrypoint sets wildcard CORS with credentials. Confirm whether these are development-only; prevent their use in production and retain verification evidence.
4. **Build the missing management-system cycles.** Assign owners and establish approved risk assessment, objectives, internal audits, management review, corrective action, and improvement records for each chosen system.
5. **Prioritize service and continuity basics.** Define the service, users and commitments; complete a BIA; set recovery objectives; test restore/rollback and critical supplier outage scenarios.
6. **Decide integration strategy.** An integrated management system may share scope, risk, audit, document control, corrective-action, and review processes, while maintaining distinct ISMS, SMS, and BCMS requirements and evidence.

## Suggested staged plan

- **Stage 1 — Scope and applicability:** confirm business/service scope, interested parties, obligations, chosen certification objectives, and responsible owners.
- **Stage 2 — Baseline and risks:** complete asset/data/supplier inventory, security risk assessment, service definition, and BIA/continuity risk assessment.
- **Stage 3 — Remediate and operate:** close priority technical gaps; implement documented procedures and collect records during normal operation.
- **Stage 4 — Test and evaluate:** exercise service incident, security incident, restore/recovery, access review, and change/release workflows; conduct internal audits and management review.
- **Stage 5 — Readiness review:** confirm evidence completeness, corrective-action closure or approved residual risks, and readiness with a qualified auditor.

## Evidence record template

| Evidence ID | Standard / theme | Artifact or operational record | Scope / environment | Owner | Collection date | Reviewer | Result | Gap / action ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TBD | TBD | TBD | TBD | TBD | TBD | TBD | Not assessed | TBD |

**Conclusion:** This is a preliminary planning map based on repository evidence reviewed on 2026-11-04. It does not confirm conformity, operational effectiveness, certification readiness, or applicability. Validate all source-code observations against current code and production configuration; use the official standards and an appropriately qualified assessor for a formal assessment.

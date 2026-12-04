# Project Assessment, Readiness Plan, and Family Pilot Brief

**Assessment date:** 2026-11-09  
**Scope:** Repository evidence reviewed for AI-Health-Coach, plus product strategy recommendations. This is a source/document review only—not a live deployment test, penetration test, clinical safety validation, legal opinion, or NIST SP 800-171 assessment.

## Executive summary

AI-Health-Coach has a promising early product direction: everyday wellness coaching combined with condition-focused guidance, retrieval over public health material, and a possible human support pathway. Its strongest potential differentiator is not the use of AI alone, but a carefully governed combination of language/local context, practical goal support, and a trustworthy handoff to qualified people.

The repository is not currently evidenced as production-ready. Important security, integration, product, safety, and operations controls are either absent from the reviewed implementation, planned in documentation, or not verified. Do not expose it publicly for real health conversations or claim compliance/readiness based on this repository review.

The branch `security/entra-auth-production-frontend` contains incomplete changes, including a production Dockerfile that expects other frontend files/configuration and a backend change that imports an auth module not yet present. Treat it as work in progress: do not merge or deploy until dependencies are implemented and the validation gates below pass.

## What was reviewed and observed

Reviewed repository evidence includes the main-branch README, roadmap, privacy notice, disclaimer, FastAPI entrypoint, QA router, React app, frontend package manifest and Dockerfile, Docker Compose file, Azure deployment workflow, and production-readiness checklist. Prior tool access showed a branch with incomplete deployment/auth changes. Files/tests were not executed as part of this assessment.

### Technical findings

| Priority | Finding | Evidence / implication | Required outcome |
|---|---|---|---|
| P0 | Current auth implementation is not complete. | Main-branch `/chat` and `/qa` do not show authentication. The work branch imports `app.auth`, but that module was not present when reviewed. | Implement real Entra access-token validation; enforce it on Chat and QA; fail closed if auth configuration is missing in deployed environments. |
| P0 | Frontend package manifest appears invalid for npm. | `frontend/package.json` was returned as YAML-like text, not JSON. `npm install`/build will fail until corrected. | Valid JSON manifest, committed lockfile, clean `npm ci`, successful build. |
| P0 | Branch Dockerfile is not independently buildable yet. | New frontend Dockerfile expects `nginx.conf`; required package/lock files were not yet fixed. | Add Nginx config, lockfile, and test the exact container build and HTTP response. |
| P0 | Frontend uses a localhost backend URL. | A deployed browser resolves localhost to the end-user device. | Configure API URL at build/runtime or route API through same-origin reverse proxy; no hard-coded deployed localhost. |
| P0 | CORS is too permissive in main. | `allow_origins=["*"]` is combined with credentials. | Explicit origin allowlist per environment; test allowed and rejected origins. |
| P0 | QA has a runtime defect and lacks demonstrated endpoint auth. | `backend/app/qa.py` uses `os.getenv` without importing `os`; route has no auth dependency in main. | Correct import; auth-protect route; test 401 and authenticated retrieval behavior. |
| P1 | Chat API contract and UI behavior are inconsistent. | Frontend sends agent/profile fields and reads active-agent/safety fields not represented by the reviewed backend API model. | Agree on typed request/response contract and integration tests; show safety and agent data only when supplied by backend. |
| P1 | Main frontend container runs Vite development server. | The main Dockerfile invokes `npm run dev`. | Build static frontend and serve via a production server; dev server is local development only. |
| P1 | Local Compose defaults are unsafe for production. | Compose publishes Postgres and uses a literal default password. | Clearly label development-only; use secrets, private networking, least privilege, backups, and managed production DB controls. |
| P1 | LLM error behavior may expose internal/provider details. | `backend/app/llm.py` returns exception text in its response fallback. | Return generic user-safe failure; log sanitized details with access control; define provider timeout/retry/circuit-breaker policy. |
| P1 | CI evidence is insufficient for release claims. | Deployment workflow's validate step compiles Python and builds frontend but does not show comprehensive backend tests, security tests, or deployment gates. | Add and require backend/frontend/security checks and protected-environment approvals; test workflow end-to-end. |
| P1 | Human support and emergency handling are described as release requirements, not verified operations. | Production readiness checklist leaves many controls unchecked; no live human escalation has been verified. | Establish service hours, ownership, triage criteria, response expectations, emergency disclaimers, and tabletop-test evidence before advertising support. |
| P2 | Installable cross-device experience is not evidenced. | There is a responsive React/Vite shell, but no verified PWA manifest/service worker/device install procedure in the reviewed main implementation. | Build and test a responsive PWA; do not cache authenticated/health content without privacy/security review. |

## Readiness decision

**Current decision: not ready for public production use.** This does not mean the idea is not worthwhile. It means the repository does not yet demonstrate the minimum verified safeguards, integration, and operations needed for a health-related service.

**NIST SP 800-171 Rev. 2:** No compliance determination can be made from repository source alone. A proper assessment needs a defined system boundary, applicable CUI determination, control-by-control assessment, policies, personnel/process controls, infrastructure evidence, implementation records, and an authorized assessment. Do not state that this application or organization is compliant based on this document. Confirm the contract/agency's required revision and assessment process with qualified compliance counsel/assessor; the contract requirement governs.

## Recommended delivery sequence and exit criteria

### Gate 0 — contain risk and preserve a verifiable baseline
- Keep the work branch unmerged; disable/avoid public deployment until review.
- Identify whether any real user/health data or secrets were ever entered into the app, logs, repo, or third-party services. If so, follow incident/privacy procedures and rotate exposed credentials.
- Mark Compose and local configuration as development-only; do not reuse default credentials in cloud.

**Exit:** no public access to an unreviewed deployment; known secrets are removed/rotated; team agrees on environment ownership.

### Gate 1 — make a clean build possible
- Fix valid `frontend/package.json`; generate/commit lockfile; use `npm ci` in CI and container.
- Add Nginx config and production image; add non-root/runtime hardening where practical.
- Fix QA `os` import and verify package/import compatibility across supported Python versions/platforms.
- Set explicit frontend/API configuration; remove fixed localhost from deployable frontend.

**Exit:** fresh checkout passes dependency installation, backend import/startup, frontend production build, container build, and HTTP smoke test.

### Gate 2 — implement identity and authorization correctly
- Register Entra External ID app/API for intended audience and configure redirect/logout URIs.
- Use a supported browser OIDC client with Authorization Code + PKCE; do not ask users to paste tokens.
- Backend validates Entra JWT signature using tenant OIDC discovery/JWKS and checks issuer, audience, expiry/not-before, and permitted scopes/roles. Treat inability to load/validate signing keys as authentication failure, not a bypass.
- Require authenticated identity on both Chat and QA. Define role/scope rules for any admin functions; never trust client-sent user IDs/roles.
- Use least-privilege app registration, HTTPS, secure token handling, logging redaction, and a documented key rotation/revocation response.
- Do not persist bearer access tokens in localStorage as the production auth design. Select and document a reviewed SPA token-cache strategy; consider a backend-for-frontend secure, HttpOnly cookie architecture if suitable, with CSRF protections.

**Exit:** tests prove no/invalid/expired/wrong issuer/wrong audience/wrong scope tokens are denied and correctly configured tokens are accepted; no production auth bypass.

### Gate 3 — functional and safety verification
- Define a single API schema for Chat/QA and make UI match it.
- Add input limits, rate/concurrency limits, provider timeouts, safe error responses, and abuse/cost controls.
- Have qualified clinical/safety reviewers assess emergency wording, false positives/negatives, boundary cases, and handoff procedures. Keyword matching alone is not adequate emergency detection.
- Test that an emergency-oriented response does not continue normal coaching and clearly directs the user to appropriate local emergency care.
- Define whether the service is wellness-only or offers clinical services; product wording, staff credentials, workflows, and regulatory review must match that decision.

**Exit:** unit, integration, security-negative, and safety scenario tests pass; review is documented by named accountable people.

### Gate 4 — production operations and controlled launch
- Use managed secrets, TLS, private DB connectivity, backups/restore tests, monitoring/alerts, audit records, dependency/image scanning, patching, WAF/edge controls as appropriate, and rollback.
- Establish privacy notice/consent, data minimization, retention/deletion, vendor assessment, incident response, and support contact process.
- Confirm health-data, telehealth, nursing/medical practice, privacy, and cross-border rules with qualified counsel for every service region before offering human clinical advice.
- Deploy to restricted staging first; validate identity, logs, alerts, app behavior, and rollback; require release approval before public exposure.

**Exit:** staging evidence, operational owners, rollback test, privacy/security review, and signoffs are recorded. Only then consider a limited, monitored pilot.

## Verification matrix to use before merge

| Area | Required checks |
|---|---|
| Backend baseline | Install pinned requirements in clean supported environment; compile/import app; run all tests; start server and verify `/health`. |
| Authentication | 401 without bearer token on Chat and QA; reject malformed, expired, wrong signature/issuer/audience tokens; enforce scopes/roles; accept only intended tenant/API audience. |
| CORS | Allowed app origin succeeds; unlisted origin receives no permissive CORS headers; production allowlist cannot silently default to wildcard. |
| Frontend | `npm ci`; production build; API URL configuration; no localhost production calls; accessible responsive layouts and user-visible auth failures. |
| Container | Build exact Dockerfiles; inspect image startup; Nginx serves built assets and SPA routes; container health/smoke test. |
| API contract | Request/response schema tests for Chat and QA; error responses do not leak stack/provider secrets. |
| PWA/device | HTTPS staging; install prompt/manual install on representative Android, iOS Safari, desktop Chrome/Edge; tablet/mobile viewport and keyboard/screen-reader checks. |
| Operations | Secret storage, log redaction, monitoring/alert ownership, backup/restore, rate limit/cost cap, rollback and incident drill. |
| Release | Required CI passes; code review; no unresolved critical findings; explicit owner approvals. |

A code change is not verified until the checks are actually run and their results are recorded. This assessment did not run them.

## Family product strategy: value proposition and boundaries

### Possible value proposition

A calm, accessible wellness companion that helps individuals and consenting families build practical habits, understand general health information, and find the next appropriate source of help—with a real-person route when the service can genuinely provide one. Local language/context and accountable human navigation may differentiate the product from generic AI, if delivered consistently and lawfully.

### Do not overpromise
- Do not describe the AI as a clinician, diagnostic system, emergency monitor, or substitute for care.
- Do not imply staff are watching chats continuously unless a staffed, measured service actually exists.
- Do not infer care jurisdiction from nationality. Ask the person to choose their current location and language; route only to services legally available there.
- Do not promise clinical advice from health assistants. Publish credentials, role boundaries, service availability, and escalation limits.
- Do not combine family accounts or reveal one member's sensitive information to relatives by default. Family sharing requires explicit, revocable consent and age-appropriate safeguards.

### Narrow pilot recommendation
1. Select one location and one or two languages with a credible local care/support pathway.
2. Interview a small, diverse set of families before collecting health data; learn their actual unmet needs and accessibility constraints.
3. Pilot non-diagnostic wellness routines and care-navigation education only. Keep real health details out of research notes unless ethics/privacy controls and consent are approved.
4. Begin with a small human support team only after role definitions, credential checks, supervision, hours, response SLAs, liability, privacy training, and escalation coverage are documented.
5. Have local qualified clinicians and legal/privacy experts review content and telehealth boundaries before any clinical service.
6. Measure user comprehension, perceived usefulness, follow-through on self-selected goals, handoff success, response time, safety events, privacy concerns, accessibility, and operating cost. Do not optimize only for engagement or number of chats.
7. Pause/adjust if people misunderstand the app as medical care, unsafe advice is observed, human handoff fails, or staff capacity is exceeded.

### Family-first product requirements
- Separate profiles and private conversations; consent-based sharing only.
- Clear “what this service can/cannot do” and when humans are available.
- Accessible, low-bandwidth, multilingual design and plain-language responses.
- User control over data, account deletion, and notification preferences.
- A useful core loop: choose a goal, get practical suggestions, reflect on progress, decide next step.
- Installable responsive PWA is a sensible early device approach for desktop/tablet/mobile, but installation, offline behavior, store distribution, and native capabilities must be tested separately. Do not cache sensitive/authenticated content by default.

## Decisions and owners to assign when staff return

- Product owner: service scope, pilot population, success metrics, commercial model.
- Clinical/safety lead: approved content, triage, escalation, supervision, review schedule.
- Security/privacy lead: data map, threat model, Entra setup, vendor/data-transfer review, retention, incident response.
- Technical lead: API contract, CI/test gates, deploy architecture, availability/rollback.
- Regional legal/compliance reviewer: licensing, telehealth, privacy, consumer-protection and contract requirements.
- Operations/support lead: real staffed hours, contact channels, response SLAs, training, escalation coverage.

Do not invent or publish staff names, qualifications, clinical coverage, certifications, or compliance claims until verified.

## References in this repository

- [Project roadmap](../ROADMAP.md)
- [Privacy notice](../PRIVACY.md)
- [Health disclaimer](../DISCLAIMER.md)
- [Production readiness checklist](final_production_readiness.md)
- [Release gate checklist](release_gate_checklist.md)


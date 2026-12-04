# Security SDLC and Verification Gates

This defines acceptance checks and evidence for the controls currently being wired into the project. Completion claims must be supported by successful CI runs; deployment owners must retain the run URL and approved risk exceptions with each release.

## Lifecycle gates

| Phase / gate | Required activity | Acceptance criteria / evidence |
| --- | --- | --- |
| Requirements and design | Identify business, functional and security requirements; assess data flows, auth boundaries, failure behavior and operational detection. | RTM IDs and owners exist; design risks have owners and decisions. |
| Implementation / pull request | Peer review transaction/error paths, auth changes and baseline updates; add/update tests. | Required review completed; tests cover success/failure paths; no secrets introduced. |
| Build / CI | Run Ruff, unit tests with coverage, dependency audit and Bandit. | All required jobs pass; failure blocks the workflow. Review findings and attach remediation or approved exception. |
| Release | Review RTM and security results, environment configuration and outstanding risks. | All gate evidence linked; no unresolved critical/high risks without a documented, approved exception. |
| Operations / post-release | Review incidents, failed transactions, anomalies and deployment feedback. | Record findings and follow-up issues; update requirements, tests, baseline and gates where lessons apply. |

## Operational controls

- `managed_transaction` commits on success, rolls back on SQLAlchemy and application exceptions, and closes the session.
- Payment license creation uses the transaction context. External payment processing and database writes are not an atomic distributed transaction; webhook retries/idempotency should be a separate follow-up before production payment reliance.
- The network baseline middleware is wired into FastAPI. It flags unexpected paths/methods, request-rate excess and server-error spikes in structured logs and a response header. It is detection-only and does not replace authorization or network controls.
- Baseline history is in-process and per worker. Production deployments should forward anomaly logs to centralized monitoring and tune thresholds using observed traffic. Do not treat the current defaults as a learned production baseline.

## Feedback procedure

For each security incident, anomaly, transaction failure pattern or post-release finding:
1. Create a tracked issue with severity, affected release, evidence, and owner; avoid including secrets or sensitive health data in logs.
2. Link affected RTM requirement(s) and assess whether requirements, tests, detection rules or gates need changes.
3. Add regression tests and update controls as part of the remediation PR.
4. Review the CI run and deployment outcome; close the issue only when acceptance evidence is linked.
5. For accepted risk, record approver, rationale, compensating controls, expiry and review date; reassess at the next release.

## Completion status

Implementation and tests have been committed, but no test runner is available through the repository-edit integration. CI must pass before these controls are considered verified for a release. See `docs/RTM.md` for per-requirement status.

# Security SDLC and Control Baseline

This project now includes a practical implementation for the requested controls:

- transaction rollback guard for failed DB writes
- network baseline monitoring middleware for unexpected request behavior
- CI security gates for lint, scanning, dependency audit and evidence checks
- structured requirements traceability matrix for business, functional and test requirements
- feedback loop artifacts for operational security updates

## Control implementation highlights

1. Transaction handling
   - `backend/app/tx.py` introduces a managed transaction context that rolls back on failure.
   - `backend/app/security_control.py` provides a standard pattern for license creation under transaction control.

2. Network behavior baseline
   - `backend/app/network_baseline.py` defines a default allowed baseline and anomaly detection rules.
   - `backend/app/security_middleware.py` configures HTTP security headers and baseline enforcement.
   - `backend/app/main.py` wires the middleware into the FastAPI app.

3. SDLC security gates and evidence
   - `.github/workflows/ci.yml` enforces lint, static analysis, dependency audit, bandit security testing, and gate evidence checks.
   - The workflow blocks release progression unless required documentation and control artifacts exist.

4. Requirements traceability
   - `docs/RTM.md` maps each requirement to its owner, control, verification method and evidence location.

5. Operational feedback and security update loop
   - `docs/SECURITY_SDLC.md` describes how post-release findings and operational security events feed back into requirements testing and controls.

## Acceptance criteria reached

- transaction rollback is implemented for DB writes
- rate/behavior anomalies can be flagged by middleware
- CI includes security validation gates and evidence checks
- requirement traceability is explicitly recorded
- security updates feed into SDLC planning and control updates

# Requirements Traceability Matrix (RTM)

Status reflects checked-in code and tests, not intended future work. CI evidence is produced by each pull request or push run; retain the run link with the release record.

| Requirement ID | Type | Requirement | Owner | Implementation | Verification | Current status |
| --- | --- | --- | --- | --- | --- | --- |
| SEC-REQ-01 | Business / functional | Failed writes roll back; processing failures do not leave partial transactions. | Backend | `backend/app/tx.py`; wired into payment license writes in `backend/app/payments.py` | `test_managed_transaction_*` in `backend/tests/test_api.py` | Implemented; automated tests added, execution pending |
| SEC-REQ-02 | Functional / security | Compare request paths, methods, rates and server errors with a configurable baseline and flag deviations. | Platform | `backend/app/network_baseline.py`; registered through `configure_app_security` in `backend/app/main.py` | `test_baseline_monitor_*` and property tests in `backend/tests/test_security_properties.py`; runtime logs and response status header | Implemented as process-local detection; centralized monitoring not implemented |
| SEC-REQ-03 | Test / release | CI runs tests, coverage, lint, dependency audit and static security scan; failures block the release gate. | Engineering | `.github/workflows/ci.yml` | GitHub Actions run status | Workflow updated; execution pending |
| SEC-REQ-04 | Business / operational | Post-release findings update requirements, tests and controls. | Security operations | Review procedure in `docs/SECURITY_SDLC.md` | Recorded incident/review and linked follow-up issue/PR | Process defined; operational adoption/evidence pending |
| SEC-REQ-05 | Business / functional / test | Trace requirements to implementation, tests, owners and release evidence. | Product and engineering | `docs/RTM.md` | RTM review and CI artifact checks | Implemented; release evidence pending |
| BUILD-REQ-01 | Build / test | Use property-based test cases for baseline behavior at boundary and unexpected-input ranges. | Backend | `hypothesis==6.112.1`; `backend/tests/test_security_properties.py` | CI pytest run | Added; execution pending |

## Gate acceptance criteria

- Unit/integration tests pass and meet the configured coverage threshold.
- Ruff, pip-audit and Bandit complete successfully with no unreviewed blocking findings.
- Required controls and RTM/SDLC artifacts exist.
- Any exception is documented with owner, scope, expiry, compensating controls and approval before release.

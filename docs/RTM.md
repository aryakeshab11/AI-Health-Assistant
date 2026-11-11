# Requirements Traceability Matrix (RTM)

| Requirement ID | Category | Requirement | Owner | Control / Artifact | Verification | Evidence | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| SEC-REQ-01 | transaction-management | Failed transactions must rollback and produce traceable failure signals. | backend-engineering | `backend/app/tx.py`, `backend/app/security_control.py` | unit and integration checks | transaction test output | implemented |
| SEC-REQ-02 | network-monitoring | Baseline network behavior must be monitored and unusual deviations must be flagged. | platform-security | `backend/app/network_baseline.py`, `backend/app/security_middleware.py` | middleware validation | logs and baseline status headers | implemented |
| SEC-REQ-03 | sdlc-gates | Security verification gates must run in CI and block progression when unmet. | engineering | `.github/workflows/ci.yml` | CI gate result | GitHub Actions check output | implemented |
| SEC-REQ-04 | feedback-loop | Operational findings must feed the SDLC backlog and controls update cycle. | security-ops | `docs/SECURITY_SDLC.md` | review record | post-release review and change log | implemented |
| SEC-REQ-05 | rtm | Requirements traceability matrix must link business, functional and test artifacts. | product-engineering | `docs/RTM.md` | RTM review | requirement-to-test mapping | implemented |

## Business and functional requirements map

| Type | Requirement | Related control | Test / Evidence |
| --- | --- | --- | --- |
| Business | Secure transaction execution and controlled release process | transaction guard + CI gate | workflow execution, rollback tests |
| Functional | Detect abnormal request behavior before it causes drift | network baseline middleware | baseline metadata / 429 anomaly responses |
| Functional | Clear evidence for release acceptance | CI gate and docs | workflow output, artifacts |
| Test | Demonstrate requirement coverage | RTM and security SDLC doc | RTM review |

## Sign-off gate

Release progression requires:

- successful CI security gate execution
- evidence of scan output for dependency and static checks
- defined owner for remediation or documented risk acceptance
- RTM review pointing to evidence for each requirement

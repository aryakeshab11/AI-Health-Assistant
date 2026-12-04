from __future__ import annotations

from typing import Any, Dict, List


SECURITY_REQUIREMENTS: List[Dict[str, Any]] = [
    {
        "id": "SEC-REQ-01",
        "requirement": "Failed transactions must rollback and produce traceable failure signals.",
        "category": "transaction-management",
        "owner": "backend-engineering",
        "verification": ["unit-tests", "transaction-rollback-checks"],
        "status": "implemented",
    },
    {
        "id": "SEC-REQ-02",
        "requirement": "Baseline network behavior must be monitored and unusual deviations must be flagged.",
        "category": "network-monitoring",
        "owner": "platform-security",
        "verification": ["middleware-baseline-tests", "rate-and-path-validation"],
        "status": "implemented",
    },
    {
        "id": "SEC-REQ-03",
        "requirement": "Security verification gates must run in CI and block progression when unmet.",
        "category": "sdlc-gates",
        "owner": "engineering",
        "verification": ["ci-security-job", "evidence-collection"],
        "status": "implemented",
    },
    {
        "id": "SEC-REQ-04",
        "requirement": "Operational findings must feed the SDLC backlog and controls update cycle.",
        "category": "feedback-loop",
        "owner": "security-ops",
        "verification": ["post-release-review", "change-log-update"],
        "status": "implemented",
    },
    {
        "id": "SEC-REQ-05",
        "requirement": "Requirements traceability matrix must link business, functional and test artifacts.",
        "category": "rtm",
        "owner": "product-engineering",
        "verification": ["rtm-review", "requirement-to-test mapping"],
        "status": "implemented",
    },
]

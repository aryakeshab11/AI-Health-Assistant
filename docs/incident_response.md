# Incident Response Plan

## Scope
This plan covers model failures, user safety issues, data privacy issues, and operational incidents affecting the AI Health Coach product.

## Incident categories

### Severity 1: Critical
Examples:
- emergency symptoms are missed or misclassified
- model provides unsafe or harmful medical advice
- user data exposure or privacy violation occurs
- system failure creates a direct risk to health or trust

Required action:
- block or disable the affected flow immediately
- notify product and engineering leads
- freeze release if the issue affects the live system
- collect logs, model version, and affected prompts
- assess whether safety triage failed
- prepare a mitigation or rollback plan
- document root cause and corrective action

### Severity 2: High
Examples:
- wrong specialist routing
- repeated incorrect health-focus selection
- model quality issue affecting major workflows
- production instability affecting core chat flow

Required action:
- pause rollout if needed
- route to safe fallback behavior
- notify stakeholders
- log issue with reproduced sample
- patch and validate before release

### Severity 3: Medium
Examples:
- copy confusion or poor onboarding clarity
- slower response times
- multilingual confusion affecting some users

Required action:
- log issue and assign for next sprint
- assess if user trust is impacted
- keep monitoring for escalation

### Severity 4: Low
Examples:
- cosmetic UI issues
- minor wording improvements
- small performance regressions without safety risk

Required action:
- add to backlog and address in normal workflow

## Incident response steps
1. Detect the issue.
2. Classify severity.
3. Contain the risk.
4. Preserve evidence.
5. Notify the proper owners.
6. Fix and validate.
7. Document the incident.
8. Review and prevent recurrence.

## Required evidence to collect
- timestamp
- user message or transcript
- model version
- active agent
- safety triage output
- app version
- route decision path
- logs and error output
- relevant config or dataset version

## Safety escalation rule
If a message contains emergency symptoms, the system must escalate to safety triage without continuing coaching flow. Any failure here is considered a Severity 1 incident.

## Communications
The team must notify:
- product owner
- engineering lead
- safety reviewer
- data/ML reviewer

Communication should be short and factual, including:
- issue summary
- impact
- severity
- current mitigation
- next action

## Rollback procedure
If a release or model update creates a risk:
- disable the affected model or route
- revert to the last known good version
- validate the rollback
- document the incident and root cause
- re-run model evaluation before re-release

## Review and learning
Every incident must include:
- root cause
- trigger condition
- affected users or flow
- fix implemented
- preventive action
- reviewer sign-off

## Minimum operating rule
No production release is considered safe if a same-class incident can recur without a documented mitigation.

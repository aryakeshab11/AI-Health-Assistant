# Operational Safety & Control (OSC) Risk Policy

## Purpose
This policy defines the minimum risk controls for the AI Health Coach product. The goal is to protect users, prevent unsafe clinical advice, and ensure model quality before release.

## Scope
This policy applies to:
- routing logic
- specialist agents
- safety triage layer
- model training and evaluation
- voice and multilingual input flow
- UI copy and onboarding guidance
- user data handling and storage

## Safety principles
1. Safety triage is a hard gate.
   - If a user shows emergency symptoms, the system must route to safety triage immediately.
   - The system must not continue normal coaching flow in emergency cases.

2. General wellness guidance is informational only.
   - The app does not diagnose or treat disease.
   - Specialist responses must be framed as educational support, not medical directives.

3. No model is released without validation.
   - Training, validation, and test splits must be used.
   - Model metrics must be reviewed before deployment.
   - Save only approved model versions.

4. Plain language is required.
   - Output must be understandable to the general public.
   - Avoid dense medical wording or false certainty.

5. The user should always see the active agent.
   - The active agent must be visible in the interface.
   - The user must understand who is responding.

## Risk categories

### 1. Safety risk
Examples:
- missing emergency symptoms
- unsafe advice escalation
- delayed triage response

Controls:
- safety triage gate
- immediate emergency redirection
- manual review for high-risk conversations
- no clinical certainty language without proper evidence

### 2. Model quality risk
Examples:
- poor classification among Tuna, Muna, Suna
- weak generalization across language and topics
- high false negative rate in safety classification

Controls:
- train/validation/test split
- model comparison before selection
- confusion matrix review
- safety-required metrics
- no save without approval

### 3. Data quality risk
Examples:
- mislabeled samples
- missing fields
- duplicate rows
- poorly cleaned transcripts

Controls:
- schema validation
- data profiling before training
- language and source checks
- manual review of edge cases

### 4. Privacy risk
Examples:
- health information stored without clear need
- retention beyond approved limits
- insecure transfer or storage

Controls:
- minimal data retention
- explicit storage and retention policy
- access restrictions
- secure storage of model artifacts and logs

### 5. UX trust risk
Examples:
- unclear language
- confusing agent names
- misleading confidence

Controls:
- plain language requirements
- user-facing labels for agents
- highlight when the answer is general guidance only

## Risk rating
Use a simple severity model:
- Severity 1: critical, immediate safety or privacy issue
- Severity 2: high, likely impact on trust or correctness
- Severity 3: moderate, needs fix but not immediate risk
- Severity 4: low, cosmetic or minor reliability issue

## Escalation path
A risk event should be escalated if:
- a user could be harmed
- the system could give unsafe medical advice
- a dataset or model is used without validation
- a privacy event occurs
- a model release is pushed before approval

Escalation owners:
- Product owner
- Engineering lead
- Safety reviewer
- Data/ML reviewer

## Required actions before release
Before a new model or release is approved:
- run validation on train/validation/test
- review F1, recall, precision, confusion matrix
- confirm safety triage metrics are acceptable
- review multilingual samples
- confirm no critical user safety issue remains open
- log the version and model metadata

## Approval policy
No model is approved for production unless:
- the validation report is reviewed
- safety-critical recall is acceptable
- the release checklist is signed off
- rollback plan is defined

## Record keeping
The product must keep records of:
- model version
- training date
- validation metrics
- dataset version
- release approval
- rollback actions

## Review cadence
- Weekly review of model metrics and incidents
- Monthly review of risk log and user feedback
- Immediate review of any safety event

## Summary
The product must remain safety-first, language-simple, and validation-driven. Emergency symptoms are not normal chat. Model quality is not assumed; it is measured, reviewed, and approved before release.

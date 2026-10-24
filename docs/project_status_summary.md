# Project Status Summary and Operational Backup

## Session summary
This project has advanced from a simple health-coach prototype into a more structured AI application with safety, governance, onboarding, agent routing, and validation planning in place.

Core progress to date:
- routing and specialist focus logic implemented
- health focus persisted in local storage
- active-agent switcher added in the interface
- onboarding flow improved
- specialist identities established: Tuna, Muna, Suna
- safety triage layer added to high-risk or emergency scenarios
- model training pipeline skeleton established
- governance documents created for risk, incident response, release control, and readiness
- confidentiality, IP, and retention policies documented

## Current status
- Product and technical core: in progress but stable
- Safety control: in place
- Model validation pipeline: in progress
- Governance and compliance foundation: in place at an internal policy level
- Legal formalities and external certification package: still pending formal signatures and legal review

## Accountability and ownership model
For an application of this type, accountability should be clear by function.

### Recommended role structure
- Product owner: owns roadmap, delivery, business priorities, acceptance criteria
- Technical lead: owns architecture, implementation quality, release discipline
- AI/ML lead: owns model quality, validation, training data, governance of model approval
- Safety reviewer: owns escalation rules, emergency triage controls, high-risk case checks
- Security/privacy lead: owns confidentiality, retention, access, GDPR/data protection controls
- Support operations lead: owns chat triage, staffing, SLAs, staffing escalation, routing rules
- QA lead: owns regression, route validation, user experience validation
- Legal/compliance reviewer: owns NDA, IP, confidentiality, external review readiness

### RACI summary
- Product decisions: Product owner
- Safety policy: Safety reviewer
- Model validation and approval: AI/ML lead
- Technical implementation: Technical lead
- Support routing rules: Support operations lead
- Confidentiality and IP: Legal/compliance reviewer
- Release readiness: Product owner + Technical lead + AI/ML lead

## Risk and control register

### Risk 1: Unsafe medical advice or emergency symptom miss
- Risk owner: Safety reviewer
- Control: emergency triage gate, hard-stop routing, no normal coaching continuation for severe symptoms
- Evidence: route tests, safety checks, manual edge-case review
- Status: control in place, continued validation required

### Risk 2: Wrong specialist routing (Tuna / Muna / Suna)
- Risk owner: AI/ML lead
- Control: route validation, model comparison, label validation, active agent visibility
- Evidence: route test suite, model comparison report, review of confusion matrix
- Status: in progress

### Risk 3: Model quality drift or poor validation
- Risk owner: AI/ML lead
- Control: train/validation/test split, model comparison, validation metrics, save only after approval
- Evidence: pipeline skeleton, release checklist, metrics report
- Status: in progress

### Risk 4: Data privacy / retention issues
- Risk owner: Security/privacy lead
- Control: retention policy, access control, anonymization, minimum necessary storage
- Evidence: retention policy document, access policy draft
- Status: documented, requires formal legal review and operational enforcement

### Risk 5: Proprietary information leakage
- Risk owner: Legal/compliance reviewer
- Control: confidentiality policy, IP ownership policy, repository access control, secure storage
- Evidence: policy documents created
- Status: policy groundwork complete, formal contracts pending

### Risk 6: User confusion or trust breakdown
- Risk owner: Product owner + UX lead
- Control: plain-language interface, visible active agent, self-help content, guided onboarding
- Evidence: onboarding and agent views in current UX
- Status: in progress

## Deliverables and action tracker

### Deliverable 1: Safety-first product flow
- Status: done in core MVP
- Owner: Technical lead + Safety reviewer
- Remaining: continue validation and edge-case checks

### Deliverable 2: Model validation pipeline
- Status: skeleton implemented
- Owner: AI/ML lead
- Remaining: create dataset, run baseline tests, compare models, choose best validated model

### Deliverable 3: Governance and control package
- Status: mostly complete
- Owner: Product owner + Legal/compliance reviewer
- Remaining: formal review, signoff, any required legal contracting

### Deliverable 4: Onboarding and trust UX
- Status: in progress
- Owner: Product owner
- Remaining: simplify UI text, complete self-help entry points, clarify health goals and safety notices

### Deliverable 5: Human support escalation capability
- Status: planned
- Owner: Support operations lead
- Remaining: live chat routing, department assignment, verification flow, reporting, SLA definition

## Remaining work as discussed
1. Validate current route tests
2. Confirm health focus selector persistence
3. Add chat active-agent switcher
4. Improve onboarding flow
5. Expand specialist coverage
6. Train and validate Tuna, Muna, Suna models
7. Review model metrics and safety edge cases
8. Formalize risk and control ownership
9. Add human support handoff framework for support, billing, troubleshooting, and account merges
10. Implement self-help and knowledge-base content
11. Finalize legal confidentiality and certification-readiness documents

## Customer support / live-chat escalation model (industry standard)
For support operations, a chat system should use a triage layer before connecting to a human agent.

### Recommended support flow
1. User enters chat
2. Bot asks for issue category:
   - troubleshooting
   - billing
   - account/security
   - account merge/request transfer
   - subscription or plan change
   - technical issue
   - medical or wellness advice
3. System checks if issue is high-risk or requires identity verification
4. If simple issue, bot provides self-help/FAQ guidance
5. If escalation is needed, system assigns to the right department based on category and queue availability
6. Human agent sees the user context and prior steps
7. Agent verifies identity before account-sensitive actions
8. Case is tagged, routed, and closed with resolution notes

### Department routing matrix
- Technical support: troubleshooting, login, app errors, connectivity issues
- Billing support: charges, refunds, invoice questions, subscription plans
- Account security: password resets, account lock, identity verification, merge disputes
- Account operations: account merge, data transfer, ownership change, duplicate accounts
- Customer success: onboarding, usage questions, product education
- Escalation / specialist queue: multi-step or high-risk support cases

### Verification requirements for sensitive flows
For account merges, billing actions, security resets, or account ownership changes, require:
- verified email or phone
- last four digits or masked account ID
- password reset or OTP confirmation
- optional KBA or customer identity validation if required by policy
- audit log of all actions performed

### Recommended SLA targets
Industry standard operating practice:
- chat bot immediate acknowledgment: under 30 seconds
- self-help resolution without human: under 2 minutes
- live-agent assignment: under 2-5 minutes based on queue load
- critical billing/security cases: immediate priority routing
- unresolved or escalated issues: transfer to specialist queue with notes

### Self-help section recommendations
Include a simple self-help portal with:
- troubleshooting guides
- billing FAQs
- account merge steps
- reset instructions
- known issues and status
- support hours
- escalation paths
- common solution articles and videos

## Industry-standard recommendations
1. Use a clear triage model
- category-based routing before live-agent handoff
2. Use queues and prioritization
- not all issues should be treated equally
3. Require verification for sensitive actions
- prevent account misuse
4. Keep the bot and human agent handoff seamless
- pass user context and prior attempts automatically
5. Track SLA and performance metrics
- average response time, resolution time, transfer rate, abandonment rate
6. Use a human fallback path for high-risk or repeated failures
7. Keep the user aware of who is responding
- bot vs live agent should be explicit
8. Maintain a support knowledge base
- reduce repetitive questions and lower cost
9. Add closed-loop analytics
- identify top support issues and opportunities for workflow improvement
10. Keep safety controls separate from support workflows
- high-risk or emergency outcome must not be handled casually by support logic

## Recommended next project actions
1. Finalize the AI health product governance package
2. Lock accountability by role and owner
3. Create a support triage matrix and routing rules
4. Define live-agent handoff logic and verification standards
5. Build self-help content and FAQ structure
6. Add live support queue routing in the chat UI
7. Validate support flows in QA and robotics-style acceptance tests
8. Add monitoring and SLA dashboards
9. Continue model training validation under the release checklist
10. Prepare the next milestone release with risk signoff

## Conclusion
The application is progressing in the right direction. The project has moved from a prototype into a more disciplined product with safety controls, validation planning, and governance structure. The next major improvements are not just technical features but operational accountability, support flow design, and formal risk/governance closure.

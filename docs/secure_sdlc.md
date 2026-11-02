# Modern Secure SDLC

## Objective
This secure SDLC defines the development, review, validation, deployment, and operational controls required for the AI Health Coach product so that security, privacy, safety, and resilience are built into the system from design through retirement.

## Core principles
- secure by design, not by patch
- least privilege and explicit trust boundaries
- privacy by default for sensitive user data
- safety by design for health-related flows
- zero trust for access and administrative operations
- secure defaults for config, deployment, and runtime
- evidence-based signoff for release and change approval
- fail safely and recover quickly

## Standards and frameworks to align with
- NIST Secure Software Development Framework (SSDF)
- OWASP ASVS
- OWASP SAMM
- ISO 27001, 27017, and 27018 where applicable
- software supply chain controls including SBOM and dependency review
- SLSA-aligned build provenance practices where appropriate

## SDLC lifecycle and security gates

### 1. Requirements and planning
Required controls:
- define product goals, user flows, and operational risks
- identify safety-sensitive workflows
- classify data sensitivity and privacy requirements
- document trust boundaries, provider boundaries, and IAM boundaries
- define support escalation paths and verification gates
- review regulatory, privacy, and compliance implications early
- document security and privacy requirements before implementation begins

Required gates:
- threat model reviewed
- data classification reviewed
- privacy impact review complete for sensitive data paths
- risk owner assigned
- security owner assigned

### 2. Architecture and design review
Required controls:
- architecture review before implementation
- threat modeling for API, model, support, and provisioning flows
- define authentication, authorization, and access routes
- define network zones and segmentation requirements
- define secrets handling and storage model
- define provider routing, provider failover, and security conditions
- define rollback strategy and recovery path
- define alerting and observability model

Required gates:
- architecture review signed off
- threat model accepted
- privacy and support flow review complete
- model and provider trust model approved

### 3. Development security controls
Required controls:
- secure coding standards
- code review for all sensitive changes
- pull request review with security-aware reviewers
- protected branch policy for main or production branches
- secrets never committed to source control
- environment variables stored in secure secret managers
- dependency and package review before use
- no direct root or privilege escalation in application code
- server-side enforcement for auth, account actions, and support decisions

Required gates:
- no secrets in repo
- no critical security issues unresolved in review
- access control logic verified in code review
- sensitive flows protected by server-side enforcement

### 4. Dependency and supply chain controls
Required controls:
- maintain a dependency inventory and version lock
- use package managers with lockfiles
- monitor vulnerabilities in dependencies
- generate and maintain SBOMs for production builds
- review transitive dependencies and update cadence
- block or quarantine high-risk packages
- verify artifact provenance and build integrity

Required gates:
- SBOM generated for release build
- package vulnerabilities reviewed and triaged
- dependency updates approved before release
- build provenance and artifact integrity validated

### 5. Build and CI/CD security
Required controls:
- security checks in CI pipeline
- static analysis (SAST) on code
- dependency scanning (SCA)
- secret scanning
- IaC scanning if infrastructure is codified
- container image scanning if Docker is used
- enforce code quality and test pass gates before merge
- sign release artifacts

Required gates:
- build passes all required checks
- no critical vulnerabilities unresolved
- required tests pass before merge
- artifacts are signed or attested before deployment

### 6. Testing and validation
Required controls:
- unit tests for core logic and security conditions
- regression tests for key user workflows
- integration tests across API, routing, provider calls, and support flows
- input validation tests
- failover and recovery tests
- authorization tests for sensitive actions
- negative tests for malformed input and abuse scenarios
- model validation tests for safety and accuracy

Required gates:
- unit tests pass
- regression tests pass
- integration tests pass
- model validation metrics reviewed
- failover tests pass
- security tests pass

### 7. Release readiness and governance
Required controls:
- release checklist signed off by engineering, product, security, and support owners
- rollback plan validated
- backup and restore tested
- support escalation flow tested
- WAF, rate limits, and network protections validated in the target environment
- incident response plan reviewed
- risk register reviewed

Required gates:
- all critical release gate checks complete
- no open critical issues without named owner and action date
- signoff recorded before deployment

### 8. Deployment and runtime security
Required controls:
- secure configuration defaults
- least privilege for services and identities
- environment variable and secret validation
- network segmentation and firewall rules
- query throttling and rate limiting
- provider quotas and circuit breakers
- IDS monitoring and log collection
- patch management and vulnerability monitoring
- user activity monitoring and audit logs
- MDM for managed devices accessing admin or operational systems

Required gates:
- deployment validation complete
- production monitoring active before public exposure
- logs and alerts validated
- rollback path ready

### 9. Operations and maintenance
Required controls:
- regular patch review and emergency patching
- monitoring of provider health, traffic, and abuse patterns
- review of access logs and admin actions
- periodic dependency review
- security incident review and lessons learned
- periodic security and privacy review
- user support workflow review

Required gates:
- operational review completed
- patch backlog reviewed
- high-risk alerts triaged
- incident response drill or review completed

### 10. Retirement and decommissioning
Required controls:
- revoke service and user access
- remove secrets and tokens
- archive logs according to retention policy
- sanitize or destroy data as required
- validate no active dependencies remain
- confirm compliance with deletion and archival requirements

Required gates:
- decommission checklist completed
- access removal confirmed
- data retention and deletion policy followed

## Security review checkpoints
This SDLC requires security signoff at the following points:
- requirements and design review
- architecture review
- pre-merge review for code changes affecting auth, support, safety, or provider flows
- pre-release review
- production deployment review

## Mandatory success criteria
The project should not move to the next lifecycle stage unless:
- all required checks pass
- all required security controls are in place
- all critical issues have owners and planned resolution dates
- evidence exists for validation and signoff

## Recommended delivery practices
- use short-lived branches and reviewable pull requests
- require CI checks for every change
- enforce branch protections and release approvals
- use immutable or signed artifacts where possible
- keep release notes and rollback notes in one place
- maintain a single operational checklist tied to the live environment

## Final release policy
A release is approved only when:
- all SDLC gates pass
- no critical security item remains unresolved
- all required testing has passed
- runtime controls are validated in the target environment
- signoff has been recorded by the required owners

## Summary
A modern secure SDLC is a continuous control framework, not a final checklist. It ensures that security, safety, and operational resilience are built into the product throughout the digital lifecycle and not added as an afterthought.

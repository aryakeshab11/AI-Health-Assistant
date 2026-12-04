# Operational Security Policy

## Objective
This policy establishes the operational security baseline for the AI Health Coach environment, covering identity, device posture, network protections, monitoring, access control, patching, incident response, and release governance.

## Scope
This policy applies to all staff, admins, developers, support operators, contractors, systems, endpoints, and services that interact with company platforms and production workloads.

## Core principles
- least privilege for all access
- zero trust for privileged and operational access
- managed devices only for staff and admin system access
- MFA required for sensitive operations and admin workflows
- explicit access approval for production systems
- secure defaults for infrastructure, services, and applications
- continuous monitoring and logging for security events
- rapid containment and remediation for incidents
- evidence-based release and change approval

## 1. Identity access control
Required controls:
- centralized identity and SSO for staff and admin access
- MFA required for admin, support, and privileged workflows
- dedicated admin accounts separated from standard user accounts
- role-based access control (RBAC) enforced for all systems
- service accounts with least privilege and rotation requirements
- immediate removal of access upon separation or role change
- conditional access based on device compliance and risk posture

Required policy:
- no privileged access from unmanaged or non-compliant devices
- no shared admin credentials
- no direct root or elevated access outside approved workflows

## 2. Device and MDM policy
Required controls:
- only managed, compliant devices may access operational systems
- device encryption required
- patch levels validated before access
- jailbreak/root detection enforced for mobile devices
- remote lock and wipe enabled
- app allowlisting enforced for managed devices
- device posture checked before access to high-risk systems

Required policy:
- personal unmanaged devices are not permitted for admin or production access
- BYOD access must be limited to managed app or containerized workflows only
- non-compliant devices must be quarantined and blocked from company access

## 3. Network and segmentation policy
Required controls:
- VLAN segmentation between user, admin, app, database, and support traffic
- explicit allowlists and firewall restrictions
- no dynamic access port negotiation enabled by default
- static port configuration for trusted production links
- admin traffic isolated from general user traffic
- allowed ports and trusted services documented and reviewed
- DHCP snooping, port security, and VLAN ACLs used as applicable
- DNS filtering and validation where required
- ARP protection and network monitoring enabled where supported

Required policy:
- production and admin network paths must be physically and logically separated
- lateral movement between segments must be denied unless explicitly approved

## 4. Application and platform security
Required controls:
- server-side enforcement of auth and authorization
- sensitive actions cannot be trusted to client-side logic
- all user actions validated server-side before execution
- request validation and schema enforcement
- proper secret storage using a managed secret store
- database access only using least-privilege service accounts
- ODBC and external connectivity restricted to approved systems
- protection against malformed requests and abuse traffic

Required policy:
- backend decision logic remains the authority for security-sensitive flows
- UI state and client-side values are never treated as trusted security signals

## 5. Monitoring, logging, and detection
Required controls:
- centralized log collection for app, infra, security, and support actions
- alerting for failed auth, suspicious behavior, network anomalies, and privilege escalation
- user activity audit logs for sensitive actions
- IDS/IPS monitoring and firewall alerting
- detection for fragmentation and malformed packet anomalies
- monitoring for rate-limit violations, abuse patterns, and provider faults
- automated alert review and escalation workflow

Required policy:
- all critical events must be retained and reviewable
- abnormal traffic patterns must be triaged quickly

## 6. DoS, DDoS, and traffic protection
Required controls:
- rate limiting and query throttling at API and backend layers
- congestion control and request shaping for burst traffic
- provider quotas and circuit breakers for upstream failure isolation
- WAF or equivalent edge protection for public-facing services
- edge filtering for malformed traffic and suspicious patterns
- DDoS response plan and escalation path

Required policy:
- public-facing traffic must be protected against abuse and overload
- throttling is mandatory, not optional

## 7. Patch management and vulnerability handling
Required controls:
- regular patch review for OS, services, and dependencies
- vulnerability scanning and triage
- emergency patching for critical or exploitable issues
- vendor and dependency update review process
- SBOM and dependency inventory maintained
- patch status tracked and reviewed by ownership

Required policy:
- no production system remains unpatched beyond defined exception and approval criteria

## 8. Backup, resilience, and recovery
Required controls:
- configuration backup for infrastructure and software
- source and artifact backup with recovery validation
- model artifact backup where applicable
- restore testing and rollback documentation
- incident playbooks for service disruption or security events
- disaster recovery plan and recovery owners

Required policy:
- rollback and recovery path must be tested before production release

## 9. Security operations and incident response
Required controls:
- defined incident ownership and escalation path
- triage and containment workflow for critical incidents
- evidence collection and log retention for investigations
- communication plan for system disruptions or security events
- root cause review and corrective action post-incident

Required policy:
- incidents involving auth, support escalation, data exposure, or service interruption must be escalated immediately

## 10. SDLC and change governance
Required controls:
- secure SDLC applied for design, build, test, release, operations, and retirement
- security review points in the lifecycle
- code review and approval before merge for sensitive changes
- test gates before release
- signed or attested build artifacts where supported
- change approval by required owners

Required policy:
- no production change proceeds without required controls and approvals in place

## 11. Release gate and enforcement
Required release checks:
- regression tests pass
- unit tests pass
- integration tests pass
- security tests pass
- provider failover and fallback tested
- support escalation and verification flows tested
- runtime protections validated in target environment
- query throttling active
- monitoring and alerting active
- backup and rollback tested
- signoff completed by required owners

Required policy:
- the release gate must be used as the active production readiness check
- uncontrolled deployment is prohibited

## 12. Decommissioning and retirement
Required controls:
- revoke access and tokens
- remove device trust and MDM association
- destroy or archive secrets as required
- remove service ownership and scheduled jobs
- validate no remaining dependencies or functional access remains
- retain evidence per retention policy

Required policy:
- system retirement must be documented and security-verified before closure

## Enforcement and review
This policy must be reviewed regularly and updated to reflect changes in technology, risk conditions, compliance needs, and operational practice.

Any exception must be formally approved, documented, time-bound, and reviewed by the appropriate security and operational owners.

## Final requirement
No staff or admin user may access production or operational systems unless they are using compliant managed devices, appropriate identity controls, and approved workflows under this policy.

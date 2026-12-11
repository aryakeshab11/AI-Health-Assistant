# Continuous Monitoring Playbook for AI Health Coach

## Executive assessment

The repository contains strong planning artifacts for security operations, incident response, and hardening, including:
- CI security checks
- a hardening guide
- DNS sinkhole and honeypot documentation
- an IR runbook
- a production readiness checklist

However, these are currently best understood as **documented controls and operating intent**, not as verified live security operations. There is no repository evidence that the production environment is actively sending logs to a SIEM, performing continuous alert triage, or running monitored detections against a live threat feed.

This means the posture is: **documented readiness, not operationally verified monitoring**.

## Principle

The system should be monitored continuously using a risk-based model built around:
1. identify
2. assess
3. respond
4. monitor
5. improve

This aligns with NIST CSF functions and NIST SP 800-61 incident handling practices.

## 1. Continuous monitoring architecture

### Required monitoring layers

- Application telemetry
  - request volume, auth failures, malformed inputs, API errors, latency spikes
  - health check failures and dependency failures
  - model/provider failures, prompt abuse, rate-limit triggers
  - suspicious admin actions

- Infrastructure telemetry
  - CPU, memory, disk, network throughput, DB latency
  - container health and crash loops
  - OS security events and failed logins
  - privileged process execution and root/admin activity

- Identity telemetry
  - MFA fatigue, login anomalies, impossible travel, repeated failures
  - service-account activity, token use, credential rotation events

- Network telemetry
  - firewall/IDS/IPS alerts
  - DNS anomalies and sinkhole hits
  - outbound connections to suspicious destinations
  - port scanning or lateral movement attempts

- Security operations telemetry
  - vulnerability scan findings
  - dependency alerts
  - secret exposure attempts
  - CI/CD pipeline security events

### Minimum operational stack

For a health-focused SaaS project in a small-to-mid environment, a practical baseline is:
- SIEM or log analytics platform (ELK / Splunk / cloud-native equivalent)
- EDR or endpoint logging for staff/admin devices
- WAF or edge filtering for public traffic
- security scanning in CI/CD
- DNS sinkhole and firewall filtering for malicious domains/IPs
- alerting channel (PagerDuty / Opsgenie / Teams / Slack escalation path)

## 2. Risk-based monitoring model

### Assets to include in monitoring scope

- frontend application
- backend API services
- database and storage
- message queue / async workers
- AI provider access and API keys
- model artifacts and metadata
- support/admin console
- staff devices and admin identities
- third-party providers and webhooks

### Risk signals to track

- repeated failed logins
- abnormal user escalation paths
- unusual outbound connections to suspicious domains
- large data downloads or mass extraction attempts
- anomalous API rate spikes or bot traffic
- token reuse / invalid session patterns
- unexpected config changes
- dependency or package security alerts
- adversarial prompt attempts or model abuse patterns
- provider outage or unusual change in model behavior

## 3. Detection categories

### A. Indicators of Compromise (IoCs)
Examples:
- known malicious IPs
- malicious domains
- hash values for suspicious artifacts
- leaked credentials or API keys
- malicious file names or signatures
- malicious or suspicious certificate metadata

### B. Indicators of Attack (IoAs)
Examples:
- repeated failed admin logins from a new IP
- privilege escalation attempts
- SQL injection attempts
- SSRF probing against internal endpoints
- unusual model API usage patterns
- signs of credential stuffing
- suspicious command execution or file writes

### C. Precursors
Examples:
- port scanning or recon behaviors
- domain enumeration or DNS exfiltration probes
- user reconnaissance against admin endpoints
- phishing attempts or malicious email lures
- odd webhook retries or malformed requests before broader abuse

### D. Early-warning metrics
Examples:
- sharp increase in 401/403 responses
- elevated error rates in auth or billing endpoints
- unusual traffic from one ASN or region
- repeated attempts to resolve blocked domains
- sudden spikes in provider token failures or cost anomalies

## 4. Detection and response workflow

### Identify
- collect telemetry from app, infra, and security stacks
- maintain an asset inventory and exposure map
- use threat intelligence feeds and IOC repositories
- classify signal type: IoC, IoA, precursor, or anomaly

### Assess
- determine if the signal affects confidentiality, integrity, or availability
- determine scope: single user, app, host, tenant, or whole environment
- assess severity by business impact and urgency
- decide if active response is needed immediately or in monitored mode

### Respond
- block IPs/domains at firewall or DNS sinkhole when appropriate
- revoke or rotate credentials if exposure is suspected
- isolate host or service from the network if required
- terminate suspicious sessions or admin tokens
- update detection rules and watchlists 
- notify incident lead and stakeholders

### Monitor
- watch for recurrence after containment
- confirm the malicious behavior is no longer active
- validate that the protection is working
- review alerts for false positives and tune rules

### Improve
- update detections and response playbooks
- add missing logs or visibility
- update allowlists/deny lists
- document lessons learned and close corrective actions

## 5. Practical controls for this repository

The repo already contains valuable building blocks. The next operational step is to connect them to an actual live pipeline.

### Use existing repo artifacts as the starting point
- `docs/security/IR_RUNBOOK.md` — response process
- `docs/security/DNS_SINKHOLE.md` — blocked-domain response pattern
- `docs/security/HONEYPOT_README.md` — isolated threat detection lab
- `docs/security/PRODUCTION_HARDENING.md` — production controls
- `docs/security/ATOMIC_TESTS_MAPPING.md` — red-team and detection mapping

### Add these operating controls

1. Threat intel feed ingestion
   - Use MISP, OpenCTI, or equivalent integration
   - Maintain a verified feed list of malicious IPs/domains/files
   - Only use reputable and reviewed sources

2. Centralized log collection
   - Send app, auth, and network logs to a secure SIEM
   - Retain logs with a documented retention period and access control

3. Alert rules
   - repeated failed logins to admin endpoints
   - unusual file downloads or outbound network attempts
   - failed auth spikes from the same IP
   - new or changed configuration files in service folders
   - changes to secrets/env files
   - provider cost anomalies or unusual model usage patterns

4. DNS and egress filtering
   - deny known malicious domains and sinkhole suspicious domains
   - block unexpected external egress paths from app services

5. Asset and vulnerability tracking
   - keep current inventory of software, hosts, containers, and dependencies
   - maintain patching and vulnerability response backlog

6. Change and release gates
   - require security review before production exposure
   - keep rollback and containment ready at all times

## 6. Practical detection examples

### Authentication abuse detection
- 10+ failed admin logins from same IP in 10 minutes
- impossible-travel login behavior
- login from new device + MFA prompt fatigue signal

### Network misuse detection
- outbound connection to sinkholed domain
- repeated DNS lookups for known malicious domains
- egress to newly observed external IPs

### App abuse detection
- repeated payloads containing script tags or bot behavior signatures
- malformed or malicious requests around authentication or admin APIs
- rate-limit breaches following query-shape abuse

### Supply chain & config tampering
- modified deployment or secrets files
- git push to protected branch from unusual automation path
- dependency alerts or unexpected package installation

## 7. Verification requirement

The organization should not claim “continuous monitoring is in place” unless it can verify all of the following:
- alerting pipeline is live and tested
- logs are centralized and retained
- detection rules are active and tuned
- incident ownership and escalation are assigned
- the team can show evidence of drill/test or incident handling
- threat intel sources are reviewed and active
- containment and recovery steps have been exercised

## 8. Conclusion

Current repository state indicates a strong **security design and planning baseline**, but not a verified operational monitoring program. The correct next milestone is to treat monitoring as a live implementation task, not just documentation.

The goal for the next phase is to move from:
- “we have runbooks and checklists”

to
- “we have active telemetry, tested alerts, and verified response workflows.”

If this project is intended for healthcare or regulated use, the required evidence should be kept outside the repo and reviewed by a designated security lead.

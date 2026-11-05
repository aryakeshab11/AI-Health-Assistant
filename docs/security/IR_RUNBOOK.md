Incident Response Runbook (IR_RUNBOOK)

Purpose
- Provide a concise playbook for triage and containment when suspicious activity is detected via honeypot, sinkhole, or alerts.

1) Detection & Triage
- Alert triggers: successful auth to honeypot, many failed logins, large binary download, outbound connections to sinkholed domains.
- Triage steps:
  - Record event id, timestamp, source IP, destination, and raw logs.
  - Determine scope: single host vs multiple hosts.
  - Capture volatile data if host accessible: netstat, running processes, open connections.

2) Containment
- Isolate the suspected host from the network (VLAN or port isolation).
- Remove any credentials or session tokens that may be compromised.
- Block related domains/IPs at firewall and DNS sinkhole.

3) Eradication
- Identify persistence mechanisms (services, scheduled tasks, registry entries), and remove them.
- Re-image hosts when integrity cannot be guaranteed.
- Rotate credentials and secrets potentially exposed.

4) Recovery
- Restore from clean backups.
- Reintroduce host to network with additional monitoring.
- Monitor closely for re-infection for at least 7 days.

5) Forensics & Evidence
- Preserve logs and disk images for investigation.
- Hash critical artifacts (SHA256) and store chain of custody notes.
- Use an isolated analysis environment (Cuckoo, sandbox) for binary analysis.

6) Communication
- Internal: inform SOC, IT operations, and CISO
- External: if PII or regulated data is involved, follow legal reporting requirements

7) Post-incident
- Produce a report with timeline, root cause, remediation performed, and lessons learned.
- Tune detection rules and update IR playbooks.


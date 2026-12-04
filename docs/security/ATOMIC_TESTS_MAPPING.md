# Atomic Red Team selected tests mapping and mitigations

This file lists a small selection of safe ATT&CK techniques that can be simulated to validate detection. For each technique, we list the ATT&CK ID, a short description, and suggested mitigations/detections.

- T1003 (Credential Dumping)
  - Description: Attempt to access password stores and hashes.
  - Mitigations: Credential vaulting, LLM-based detection of suspicious memory access patterns, restrict local admin privileges.
  - Detection: Monitor for lsass dump attempts, Mimikatz-like processes.

- T1078 (Valid Accounts — password spraying)
  - Description: Attempts to log in with common credentials against many accounts.
  - Mitigations: Rate-limit authentication, enforce 2FA, detect rapid failed auth patterns.
  - Detection: Alert on many failed logins across multiple accounts from same source.

- T1041 (Exfiltration over C2 channel — simulated benign callback)
  - Description: Simulate beaconing to a lab C2 server that returns benign payloads.
  - Mitigations: Egress filtering, proxy TLS inspection, sinkholing known malicious domains.
  - Detection: Monitor for periodic outbound connections to rare domains.

- T1566 (Phishing)
  - Description: Test open-source phishing templates or spearphish simulations in a controlled manner.
  - Mitigations: Email filtering, link sandboxing, user training.
  - Detection: Sandbox URLs and analyze payloads.

Note: This mapping is intended for planning emulation runs and does not contain exploit payloads.

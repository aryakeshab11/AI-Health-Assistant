# Honeypot Lab — Overview & Safe Deployment

This README shows how to deploy a small honeypot lab safely for monitoring, threat collection, and detection tuning. **Do not run this on a production network.**

Goals
- Attract opportunistic attackers and capture TTPs (brute force, shell downloads, attempted exploitation)
- Generate telemetry for tuning IDS/EDR and SIEM
- Serve as an early-warning signal for compromise

High-level guidance
1. Always run honeypots in an isolated network segment / VLAN with no direct access to production systems.
2. Use a dedicated collector host (ELK/Grafana Loki/Splunk) for logs and alerts.
3. Create alert rules for: new connections, high authentication failure rates, file downloads, binary uploads, and suspicious outbound connections.
4. Treat any captured artifact as potentially malicious. Analyze only in an isolated malware lab / sandbox.

Included artifacts
- docker-compose-honeypot.yml — example Docker Compose with Cowrie SSH/Telnet honeypot and a simple HTTP sink for captured downloads.
- Example logging and ELK ingestion notes (below)

Logging & alerting
- Configure Cowrie to forward JSON logs to a centralized collector (Filebeat or Fluentd).
- Keep logs for at least 90 days for forensic capability and evidence capture.
- Add automated alerts to your incident channel (Slack/PagerDuty) for high-severity events.

Deployment steps (quick)
1. Create an isolated lab network or VLAN.
2. Copy docker-compose-honeypot.yml to the isolated host.
3. Edit configuration values (paths, external ELK endpoint, TLS) and ensure no admin credentials are hard-coded.
4. Start the stack:
   docker compose -f docker-compose-honeypot.yml up -d
5. Validate logs are ingested into your SIEM.

Caveats & safe practices
- Never bridge the honeypot network to your corporate network.
- Rotate and isolate storage where artifacts are kept.
- Do not run honeypot on a host with valuable credentials or keys.
- Periodically snapshot VM/host state for forensic preservation.

References
- Cowrie: https://github.com/cowrie/cowrie
- TPot: https://github.com/telekom-security/tpotce
- Canarytokens: https://canarytokens.org


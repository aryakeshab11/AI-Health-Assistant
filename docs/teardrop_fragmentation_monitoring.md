# Teardrop and Fragmentation Monitoring Policy

## Objective
This policy defines the monitoring, detection, and mitigation controls for teardrop and fragmentation-based attacks that can degrade or disrupt host, firewall, or network service availability.

## Threat summary
A teardrop attack is a denial-of-service technique in which fragmented IP packets overlap in a way that causes a target host or firewall to fail or crash while reassembling them.

## Required monitoring controls
- IDS / IPS monitoring for fragmented packet anomalies
- firewall logging for malformed or oversized fragments
- host-level packet inspection where supported
- centralized SIEM or log collection for network anomalies
- alerting on sudden fragmentation spikes or malformed packet bursts
- rate-limit or block suspicious fragmented traffic patterns

## Operational detection signals
- repeated malformed fragmentation attempts
- unusual fragmentation rates from a single source
- packet overlaps, abnormal fragment sizes, or reassembly errors
- service instability coinciding with fragmented traffic bursts
- increased firewall drops or host resets during suspicious traffic windows

## Required mitigations
- keep all OS, network hardware, and security software patched
- use modern firewalls and IDS/IPS capable of fragment validation
- disable or restrict unsupported or vulnerable network paths
- use ingress filtering and packet sanity checks
- apply rate limiting and connection thresholds at the edge
- reduce exposure using network segmentation
- isolate public-facing services behind WAF or DDoS protection layers
- use DoS and DDoS protections for burst traffic and edge attack mitigation

## Response workflow
1. detect anomalous fragmented traffic
2. correlate with IDS / firewall / host logs
3. block or rate-limit offending source at the firewall or edge
4. isolate affected service or VLAN if needed
5. confirm host resiliency and service availability
6. document incident and review for mitigation improvements

## Review and governance
This policy must be reviewed as part of the broader production security baseline and monitored continuously. Fragmentation attacks should be treated as a live network-resilience and operational risk, not a one-time firewall setting.

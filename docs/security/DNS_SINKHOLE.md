DNS Sinkhole (RPZ) — Overview

Purpose
- Redirect known-malicious domains to an internal sinkhole IP so infected hosts will contact a controlled server. This helps discover compromised hosts and block communications with C2.

Approach
- Use Response Policy Zones (RPZ) with a DNS server (BIND) or use a managed DNS firewall that supports RPZ/deny-lists.
- Log all sinkhole queries and correlate source IPs with internal assets.

Example (Bind9) RPZ config snippet

1) rpz.zone (example)

$TTL 2h
@ IN SOA localhost. root.localhost. (
  20261018 ; serial
  1h       ; refresh
  15m      ; retry
  30d      ; expire
  2h )     ; minimum

; Map malicious domains to your sinkhole IP (e.g., 10.0.0.10)
malicious.example.com CNAME .
badactor.com CNAME .

2) named.conf.local excerpt

zone "rpz.local" {
  type master;
  file "/etc/bind/rpz.zone";
  allow-query { none; };
};

options {
  response-policy { zone "rpz.local"; };
};

Sinkhole server
- Provision an internal web server (10.0.0.10) to receive sinkholed requests, return 200 OK, and log all requests for analysis.
- Alternatively, return NXDOMAIN if you prefer to completely block resolution; NXDOMAIN can break legitimate tools, so prefer a sink IP.

Logging & analysis
- Correlate sinkhole logs with DHCP logs and internal asset inventories to identify infected hosts.
- Create automated alerts for repeated queries from the same host for multiple malicious domains.

Caveats
- Avoid sinkholing domains that could cause major service disruption. Maintain a whitelist.
- Test changes in a staging environment before rolling to enterprise DNS.


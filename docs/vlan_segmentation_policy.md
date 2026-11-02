# VLAN Segmentation and Traffic Isolations Policy

## Objective
Separate network traffic by purpose to reduce lateral movement, reduce exposure, and isolate risk.

## Recommended segmentation
- admin VLAN for privileged access only
- app VLAN for product and API traffic
- database VLAN for data access only
- support VLAN for support tooling and operational access
- public-facing VLAN or edge layer for ingress only

## Rules
- deny unnecessary inter-VLAN communication
- use ACLs to enforce route restrictions
- isolate management plane from application plane
- block insecure or unnecessary ports by default
- keep admin and support traffic separate from user-facing services

## Additional protections
- DHCP snooping
- port security
- dynamic ARP inspection
- VLAN ACLs
- restrict trunking to approved devices only
- monitor for VLAN hopping or MAC flooding indicators

## Readiness requirement
The deployment must implement and validate network segmentation before production use.

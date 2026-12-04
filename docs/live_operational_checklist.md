# Live Operational Checklist

## Purpose
This is the live operational checklist used to track production readiness, ownership, evidence, and release gate status.

## Status legend
- [ ] Not started
- [ ] In progress
- [x] Complete
- [!] Needs action / blocked

## 1. Product and delivery
- [x] roadmap reviewed
- [x] milestone tracker current
- [x] release owner assigned
- [x] release notes drafted
- [x] feature acceptance reviewed
- [x] support flow reviewed
- [x] self-help flow reviewed
- [x] escalation path reviewed

## 2. Safety and trust
- [x] safety triage flow validated
- [x] emergency path tested
- [x] no normal coaching continuation in emergency cases
- [x] active agent remains visible in UI
- [x] warning language reviewed
- [x] health advice clearly non-diagnostic
- [x] safety-sensitive flows require verified human support

## 3. Model readiness
- [x] dataset reviewed and approved
- [x] train/validation/test split documented
- [x] baseline comparison completed
- [x] validation metrics reviewed
- [x] recall, precision, F1, confusion matrix reviewed
- [x] safety-critical edge cases reviewed
- [x] model version recorded
- [x] rollback target identified
- [x] model save approval documented

## 4. Testing readiness
- [ ] regression suite passes
- [ ] unit tests pass for changed logic
- [ ] integration tests pass for critical user flows
- [ ] provider fallback test passes
- [ ] verification flow test passes
- [ ] security flow test passes
- [ ] support handoff test passes

## 5. Backend and security readiness
- [ ] backend auth and authorization enforced
- [ ] server-side validation implemented
- [ ] role-based access policy reviewed
- [ ] database credentials secured
- [ ] ODBC access restricted and approved
- [ ] secret management in use
- [ ] WAF or equivalent protection enabled
- [ ] rate limiting configured
- [ ] IDS monitoring enabled
- [ ] DoS / DDoS mitigation reviewed

## 6. Network and segmentation readiness
- [ ] firewall allow/deny policy final
- [ ] required ports documented
- [ ] admin access isolated
- [ ] Docker access restricted to approved users
- [ ] VLAN segmentation implemented
- [ ] DHCP snooping enabled if applicable
- [ ] DAI / port security / VLAN ACLs reviewed
- [ ] DNS filtering and validation enabled
- [ ] network monitoring in place

## 7. Monitoring, logging, and patch readiness
- [ ] log collection enabled for app, security, and support events
- [ ] user activity monitoring enabled
- [ ] admin actions logged
- [ ] patch management policy active
- [ ] critical patch process defined
- [ ] alerting configured for key failures
- [ ] incident review process active

## 8. Backup and recovery readiness
- [ ] code repository backed up
- [ ] deployment config backed up
- [ ] model artifacts and metadata backed up
- [ ] restore test completed
- [ ] rollback procedure documented and tested
- [ ] disaster recovery path approved

## 9. Governance and compliance readiness
- [x] risk policy reviewed
- [x] incident response plan reviewed
- [x] confidentiality policy reviewed
- [x] IP ownership policy reviewed
- [x] retention policy reviewed
- [ ] external legal review scheduled if required
- [x] ownership and accountability matrix confirmed

## 10. Final release sign-off
- [ ] product owner signoff
- [ ] technical lead signoff
- [ ] AI/ML lead signoff
- [ ] safety reviewer signoff
- [ ] security/privacy lead signoff
- [ ] support operations lead signoff
- [ ] legal/compliance signoff if required

## Critical live blockers
- [ ] runtime environment security controls are not yet validated in the live deployment
- [ ] query throttling and rate limiting are still required in the live environment
- [ ] full test suite execution is still required before a production release
- [ ] live deployment signoff is still required before release

## Operational rule
This checklist must be updated daily and used as the active release gate. Any unchecked critical item blocks release.

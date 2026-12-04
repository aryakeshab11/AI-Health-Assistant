# Production Release Gate Checklist

## 1. Product readiness
- [ ] roadmap updated and approved
- [ ] milestone tracker current
- [ ] release owner assigned
- [ ] release notes drafted
- [ ] feature acceptance reviewed
- [ ] support flow reviewed
- [ ] self-help flow reviewed
- [ ] escalation path reviewed

## 2. Safety and trust readiness
- [ ] safety triage flow validated
- [ ] emergency path tested
- [ ] no normal coaching continuation in emergency cases
- [ ] active agent remains visible in UI
- [ ] warning language reviewed
- [ ] health advice is clearly informational and non-diagnostic
- [ ] security-sensitive flows require verified human support

## 3. Model readiness
- [ ] dataset reviewed and approved
- [ ] train/validation/test split documented
- [ ] baseline comparison completed
- [ ] validation metrics reviewed
- [ ] recall, precision, F1, and confusion matrix reviewed
- [ ] safety-critical edge cases reviewed
- [ ] model version recorded
- [ ] rollback target identified
- [ ] model save approval documented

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
- [ ] risk policy reviewed
- [ ] incident response plan reviewed
- [ ] confidentiality policy reviewed
- [ ] IP ownership policy reviewed
- [ ] retention policy reviewed
- [ ] external legal review scheduled if required
- [ ] ownership and accountability matrix confirmed

## 10. Final release sign-off
- [ ] product owner signoff
- [ ] technical lead signoff
- [ ] AI/ML lead signoff
- [ ] safety reviewer signoff
- [ ] security/privacy lead signoff
- [ ] support operations lead signoff
- [ ] legal/compliance signoff if required

## Release decision
Release is allowed only if all required gates are completed and no critical item remains open.

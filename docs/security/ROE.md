# Rules of Engagement (ROE) Template for Security Testing

This template must be completed and signed before any tests that emulate adversary behavior are executed.

Project / Engagement name:
Scope (assets/IP ranges):
Start date / time (UTC):
End date / time (UTC):
Authorized testers (names and contact emails):
Business stakeholders / emergency contacts:
Out-of-band emergency contact (phone):
Allowed activities:
- Atomic Red Team technique simulations (pre-approved list only)
- Running scans against scoped assets
- Verbal social engineering is NOT allowed

Prohibited activities:
- Targeting production customer data stores
- Denial-of-service attacks that impact production services
- Deploying or using real malware/exploits against production systems

Authorization:
- Authorized by (name & title):
- Signature:
- Date:

Operational constraints:
- Testing windows and blackout periods
- Expected monitoring channels (Slack/PagerDuty)
- Rollback & mitigation plan

Data handling & retention:
- Test logs and captures stored in secure location for X days
- Access to captured artifacts restricted to the red-team and SOC

Legal & compliance:
- Confirmed by legal (name & date):

This ROE must be attached to the test plan before any execution.

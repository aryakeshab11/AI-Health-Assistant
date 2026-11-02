# Device and MDM Policy for Staff and Admin Access

## Objective
This policy defines the required controls for staff and administrative access to company systems, ensuring that only managed, compliant, and authenticated devices can access operational and support resources.

## Scope
This policy applies to:
- staff devices used for operational work
- admin devices used for system access or support tools
- contractor devices approved for company access
- mobile devices used for operational workflows
- any device that can access support dashboards, infrastructure, or internal services

## Policy principles
- only managed and compliant devices are permitted to access company systems
- no unmanaged devices are allowed to access privileged systems
- MFA is required for all privileged and administrative access
- least privilege is enforced for all roles
- devices must be encrypted and patched before connecting to company systems
- access is revoked when a device is lost, stolen, non-compliant, or deprovisioned

## Device compliance requirements
Before a device is allowed to access corporate systems, it must meet all of the following:
- full-disk encryption enabled
- OS version supported and up to date
- security patches applied
- device not rooted / jailbroken / tampered
- screen lock enabled with passcode or biometric lock
- MDM agent installed and active
- device marked as managed by the organization
- remote lock and wipe capability enabled
- approved applications only
- no unapproved sideloaded applications on managed devices

## Access model
### Standard staff access
- access allowed only from managed, compliant devices
- MFA required for all sensitive access paths
- browser or app access limited to approved corporate applications
- no use of unmanaged personal devices for admin or production tasks

### Admin access
- admin access requires managed device plus MFA
- device must be in compliance and approved by the organization
- privileged tasks must use dedicated admin accounts
- activity logging enabled for all admin actions
- access is limited to approved resources only
- admin access is revoked immediately upon role change or termination

### BYOD and personal devices
- personal devices may be allowed only through strict managed access patterns
- access should be limited to approved apps and managed containers when possible
- do not allow direct access to production infrastructure from unmanaged devices
- unmanaged personal devices cannot access privileged accounts or admin tools

## MDM controls
Required MDM features:
- device enrollment and identity binding
- compliance reporting
- remote wipe and lock
- app allowlisting and restriction
- certificate-based access where feasible
- OS and security patch enforcement
- geolocation or risk-based policy if used by the organization
- device posture checks before access to business apps
- revoked access on non-compliance

## Identity and access controls
- use centralized SSO where possible
- require MFA for all privileged access
- separate admin accounts from normal user accounts
- enforce conditional access based on device compliance and location
- revoke access immediately for role changes, contract end, or policy violations

## Operational controls
- log login and access attempts
- alert on failed device compliance checks
- review admin activity regularly
- remove stale device registrations
- quarantine non-compliant devices automatically
- maintain an inventory of devices and owners

## Security incident handling
If a device is lost, stolen, compromised, or non-compliant:
- immediately isolate the device from corporate access
- revoke access tokens and app sessions
- trigger remote wipe or lock if policy permits
- review logs and identify any data exposure
- open incident review if required

## Deprovisioning
When a user leaves the organization or changes roles:
- remove the device from MDM management
- revoke all access tokens and apps
- remove SSO access and device trust
- verify that no privileged access remains
- archive audit records where required

## Enforcement and review
This policy will be reviewed at regular intervals and whenever security requirements, device posture standards, or organizational access patterns change.

## Final requirement
No staff or admin user may access company operational systems from an unmanaged or non-compliant device.

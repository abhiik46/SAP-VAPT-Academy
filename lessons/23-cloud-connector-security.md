# Lesson 23 — SAP Cloud Connector security
**Time:** 2 hours | **Lab:** fictional design.

## Theory (40 min)
Cloud Connector supports connectivity from BTP to selected internal resources over a protected connection initiated from the on-premises side. Resource exposure, subaccount trust, authentication and backend authorization are separate controls. Restrict exposed resources to business needs, review certificates and administrator roles, and monitor relevant audit events. An encrypted tunnel alone is not proof of least privilege.

```mermaid
flowchart LR
 A[BTP app] --> B[Connectivity service]
 B <--> C[Cloud Connector: approved resources]
 C --> D[Internal SAP service]
 E[Identity and role policy] --> A
 F[Backend authorization] --> D
```

## Exercise (55 min)
A fictional integration needs only one internal read-only catalog resource. Design the smallest approved resource mapping and separate permissions for connector administration and application data. Identify evidence for subaccount trust, resource restrictions, certificate lifecycle, network boundaries and denied-access logging. Propose a review process for newly requested paths. Do not configure or probe real connector resources without approval.

## Assessment (20 min)
Explain the tunnel, resource mapping, virtual endpoint, backend authorization and audit ownership. Pass 4/5. Notes 5 min.
References: [SAP Cloud Connector access control](https://help.sap.com/docs/connectivity/sap-btp-connectivity-cf/configure-access-control), [Cloud Connector audit logs](https://help.sap.com/docs/connectivity/sap-btp-connectivity-cf/manage-audit-logs), [secure connectivity](https://learning.sap.com/courses/architecting-security-for-sap-business-technology-platform/exploring-secure-connectivity-in-sap-btp).

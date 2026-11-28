# SAP HANA, BTP and connectivity security field reference

Review product edition and shared responsibility first. The following are assessment questions, not mandatory settings for every service.

## HANA
- Which tenant and database identity is used? Distinguish system, object and analytic privileges where applicable.
- Is reporting access read-only by business design? Review effective grants with DBA, not just role names.
- Are connections, key ownership, audit policy, retention and backup/recovery appropriate for the edition?
- Does a direct database path bypass application business authorization? Verify approved network paths and identity scope.
- Record version, correction evidence and regression for applicable notes.

## BTP
- Which global account, subaccount, environment and service is in scope?
- Distinguish platform role collections, application roles, identity-provider trust and service credentials.
- Review destinations for business owner, target, identity propagation, secret lifecycle and least privilege.
- Review application tenant/organization boundaries and approved deployment lifecycle.
- Confirm audit/monitoring availability for each service, not just the platform as a whole.

## Cloud Connector
- Verify approved backend resource exposure and mapping, certificate and trust lifecycle, responsible administrator and audit evidence.
- An allowed connector route is not permission for every backend operation. Backend authorization still applies.
- Test only approved application behavior; never probe shared SAP cloud infrastructure or unrelated internal resources.

## Evidence examples
A fictional reporting identity has an effective write grant: request approved policy, verify scope with DBA and propose removal only after dependency review. A connector mapping export is missing: status unknown. A platform administrator is assigned application business privileges: verify whether that combination is approved; do not assume all administrators can read all business data.

Sources: [SAP BTP Security Recommendations](https://help.sap.com/docs/btp/sap-btp-security-recommendations-c8a9bb59fe624f0981efa0eff2497d7d/sap-btp-security-recommendations), [Cloud Connector access control](https://help.sap.com/docs/connectivity/sap-btp-connectivity-cf/configure-access-control), [SAP HANA auditing](https://help.sap.com/docs/SAP_HANA_PLATFORM/b3ee5778bc2e4a089d3299b82ec762a7/ddcb6ed2bb5710148183db80e4aca49b.html).

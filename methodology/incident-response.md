# SAP incident response: defensive field guide
Use the organization's incident response policy, evidence handling and SAP/provider guidance; this is not a substitute for an incident commander.

## Triage
- Confirm affected component, version, exposure and reported exploitation status.
- Preserve relevant records under incident authority before making changes. Coordinate Basis, database, cloud, network, identity and business teams.
- Compare observed events with known-good change windows and authorized activity. Treat unexplained behavior as a hypothesis until verified.

## Evidence source map
| Component | Candidate records |
|---|---|
| ABAP | Security Audit Log, authorized user/role change records, relevant application logs |
| HANA | Configured database audit trails, relevant identity and privilege changes |
| Web layer | Reverse proxy / ICM access and error logs, relevant application events |
| Cloud Connector | Configured audit logs, approved resource and administration changes |
| BTP | Applicable service audit records, identity-provider and application events |

Availability, retention and event formats vary. Restrict access, preserve time zone and provenance, avoid copying credentials or personal data into public repositories.

## Response
Contain under incident command; assess business dependencies, coordinate patches and identity remediation, validate recovery and monitor for recurrence. A patch does not establish absence of compromise. Document root cause, evidence gaps, impact, lessons and owners. Do not perform unsupervised changes in a production SAP system.

Sources: [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final), [ABAP audit logging](https://help.sap.com/docs/ABAP_PLATFORM_NEW/621bb4e3951b4a8ca633ca7ed1c0aba2/8aa8b5386f64b555e10000009b38f8cf.html?version=202310.000), [HANA audit](https://help.sap.com/docs/SAP_HANA_PLATFORM/b3ee5778bc2e4a089d3299b82ec762a7/ddcb6ed2bb5710148183db80e4aca49b.html), [Cloud Connector logs](https://help.sap.com/docs/connectivity/sap-btp-connectivity-cf/manage-audit-logs).

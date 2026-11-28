# SAP security architecture atlas

Version-dependent conceptual diagrams. These are not deployment blueprints; verify actual topology, edition and responsibility with the owner.

## Classic ABAP landscape
```mermaid
flowchart LR
 GUI[SAP GUI] --> A[ABAP app server]
 U[Browser] --> W[Web Dispatcher optional]
 W --> I[ICM / HTTP service]
 I --> A
 R[Approved integration] --> G[RFC Gateway]
 G --> A
 A --> D[(Database)]
 A <--> C[Central services: message/enqueue]
```
SAP GUI uses its own protocol path; HTTP and RFC services are distinct. Message/enqueue services coordinate the application landscape. Do not infer network topology from system IDs or default port conventions.

## SAP cloud and integration
```mermaid
flowchart LR
 Id[Identity provider] --> App[BTP application]
 U[Business user] --> App
 App --> Dest[Approved destination / connectivity]
 Dest --> CC[Cloud Connector]
 CC --> ERP[Internal ERP service]
 ERP --> DB[(Business data)]
```
Platform authorization, application business authorization, resource exposure and backend identity are independent controls. Confirm which connectivity pattern is deployed, and who owns each hop.

## Assessment matrix
| Component | Boundary | Evidence |
|---|---|---|
| GUI / Fiori | User identity and interface | Approved account policy, session and backend tests |
| ABAP | Business operations and data | Role matrix, authorization checks, code review |
| RFC | System-to-system identity and function | Redacted destinations, policy and service roles |
| ICM / Web Dispatcher | HTTP processing and network trust | Version, TLS, approved routing and audit |
| HANA | Database privilege and tenant separation | Effective grants, encryption, auditing |
| AS Java | Distinct component and application stack | Version inventory, patch evidence, identity |
| BTP | Platform and app roles | Subaccount inventory, role collections, application policy |
| Cloud Connector | Internal resource access | Mapping, trust, certificates and logs |
| DEV/QAS/PRD | Change and release boundary | Transport policy, approvals, production restrictions |

## Evidence and troubleshooting
If an HTTP request fails, separate connectivity, TLS, identity, authorization, CSRF and business-validation errors. If an RFC integration fails, ask the owner to check network reachability, destination identity, function authorization and gateway policy in its approved context. Never bypass a control to troubleshoot. If scanner applicability is unclear, verify actual component versions rather than using a product label.

References: [SAP ABAP security guide](https://help.sap.com/docs/ABAP_PLATFORM_NEW/864321b9b3dd487d94c70f6a007b0397/7e2a132eaaab4b4dbbf78aa846a260b6.html), [SAP BTP Security Recommendations](https://help.sap.com/docs/btp/sap-btp-security-recommendations-c8a9bb59fe624f0981efa0eff2497d7d/sap-btp-security-recommendations), [CAP security](https://cap.cloud.sap/docs/guides/security/).

# RFC and SAP network controls

RFC is a remote function communication mechanism; an RFC destination defines connectivity and other settings. Gateway controls govern external program activities. SAP documents secinfo for program starts and reginfo for program registration. Exact syntax, defaults and behavior depend on version. Assess approved design against effective settings; never weaken controls to test a production environment.

| ID | Control | Evidence |
|---|---|---|
| NET01 | Network segmentation | Approved flow matrix, firewall rules, owner review |
| NET02 | RFC destination inventory | Redacted destination list and purpose |
| NET03 | Service identities | Account type, ownership, privilege review and credential lifecycle |
| NET04 | Trusted connections | Documented trust, explicit approval and access restrictions |
| NET05 | Gateway program start | Effective secinfo policy and business justification |
| NET06 | Gateway registration | Effective reginfo policy and approved program inventory |
| NET07 | Message server | Access controls, patch applicability, network restrictions |
| NET08 | SAProuter | Approved routing policy, patch and log evidence |
| NET09 | Web Dispatcher / ICM | TLS policy, backend validation, approved HTTP routes |
| NET10 | Observability | Reviewed logs, retention and alert ownership |

Read-only evidence first; involve Basis and network owners. Do not publish destination passwords or route details. Reference: [RFC Gateway security parameters](https://help.sap.com/docs/ABAP_PLATFORM_NEW/621bb4e3951b4a8ca633ca7ed1c0aba2/48ad5b358bc96744e10000000a421937.html).

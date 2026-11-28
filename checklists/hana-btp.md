# HANA and BTP controls

| ID | Control | Evidence |
|---|---|---|
| DB01 | HANA access boundaries | Network diagrams and permitted clients |
| DB02 | Database identities | Role grants, ownership and least-privilege review |
| DB03 | Encryption | Transport and at-rest settings, key ownership |
| DB04 | Auditing | Audit policies, retention, approved sample logs |
| DB05 | Patch and recovery | Version evidence, patch records, restoration test |
| BTP01 | Account governance | Global account/subaccount inventory and accountable owners |
| BTP02 | Identity trust | Approved identity providers and role collections |
| BTP03 | Application access | Application-specific role and tenant checks |
| BTP04 | Destinations | Purpose, identity model and secret lifecycle (redacted) |
| BTP05 | Cloud Connector | Approved exposed resources, access policy and certificate lifecycle |
| BTP06 | Monitoring | Audit log access, alert routing and incident plan |

Cloud responsibilities vary by service and edition. Do not assume platform role collections grant identical application or ABAP privileges. Obtain provider approval where necessary. Sources: [SAP Help](https://help.sap.com/), [BTP learning](https://learning.sap.com/courses/discovering-sap-business-technology-platform-1).

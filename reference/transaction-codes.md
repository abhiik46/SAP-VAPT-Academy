# SAP security transaction reference

Classic ABAP transactions vary by release and permissions. These are administrative interfaces, not universal pentest commands. Request read-only evidence through authorised Basis and security owners. Do not change production settings.

| Transaction | Purpose | Evidence to request |
|---|---|---|
| SU01 | User administration | Redacted user record and account type |
| SUIM | User information system | Role and user reports |
| PFCG | Role maintenance | Approved role design and generated profile status |
| SU53 | Recent failed authorization check analysis | Context-specific failure evidence |
| STAUTHTRACE | Authorization tracing | Approved, narrowly scoped trace |
| RZ10 | Profile maintenance | Approved persistent configuration |
| RZ11 | Profile parameter inspection | Effective value and metadata |
| SM59 | RFC destination administration | Redacted inventory and owners |
| SMGW | Gateway monitor | Approved external program inventory and ACL evidence |
| SICF | HTTP service administration | Approved active-service list |
| SMICM | ICM monitoring | Approved service and TLS evidence |
| SM20 | Security Audit Log analysis (classic) | Redacted audit events |
| ST22 | ABAP runtime error analysis | Redacted diagnostic evidence |
| SNOTE | Note Assistant | Relevant note applicability and correction status |
| ATC | ABAP Test Cockpit | Reviewed findings and dispositions |

Sources: [SAP Help](https://help.sap.com/), [ABAP authorization concept](https://learning.sap.com/courses/exploring-the-authorization-concept-for-sap-s-4hana-and-sap-business-suite), [Gateway security files](https://help.sap.com/docs/ABAP_PLATFORM_NEW/621bb4e3951b4a8ca633ca7ed1c0aba2/e216d0427a2440fc8bfc25e786b8e11c.html).

# SAP authorization fundamentals workbook

Required after Basis. Official reading: [System Security Fundamentals](https://learning.sap.com/courses/exploring-the-fundamentals-of-sap-system-security), [ABAP authorization terminology](https://learning.sap.com/courses/exploring-the-authorization-concept-for-sap-s-4hana-and-sap-business-suite/explaining-elements-and-terminology-of-the-abap-authorization-concept), [Maintaining User Authorizations with Roles and Profiles](https://learning.sap.com/courses/technical-implementation-and-operation-i-of-sap-4hana-and-sap-business-suite/maintaining-user-authorizations-with-roles-and-profiles), [Troubleshooting Authorization Checks](https://learning.sap.com/courses/exploring-the-authorization-concept-for-sap-s-4hana-and-sap-business-suite/troubleshouting-authorization-checks), and [Fiori authorization concept](https://learning.sap.com/courses/exploring-the-authorization-concept-for-sap-fiori-on-sap-s-4hana).

## 1. The mental model
User identity → assigned role → generated authorization profile (classic ABAP) → effective authorization data → runtime checks. Authorization object groups fields; authorization assigns permitted values. A transaction start check alone is insufficient to authorize every business action. An application can perform additional checks. For example ACTVT may represent display (03) or change (02), and BUKRS a company code. Values must be understood in context of the actual object. SAP's course illustrates company-code checks using F_BKPF_BUK; consult [Identifying Authorization Checks](https://learning.sap.com/courses/exploring-the-authorization-concept-for-sap-s-4hana-and-sap-business-suite/identifying-authorization-checks-in-the-sap-system).

Common classic ABAP user types: dialog (interactive individual), system (internal communication/background), communication (external non-dialog communication), service (shared interactive use with special considerations), reference (not for logon; additional authorizations). Select the correct type, owner and lifecycle; confirm exact behavior against the installed release.

Single role bundles menu and authorizations; composite role groups single roles. Derived roles may share a parent menu/authorization design with differing organizational values. PFCG maintains roles and generation, SU01 maintains users, SUIM supports reporting, SU53 helps diagnose failed checks. STAUTHTRACE can help authorized administrators analyze checks in a scoped trace; it is not a general-purpose log of all actions. Do not grant broad access just to resolve a failure. Fiori content visibility and backend business checks are both relevant; BTP and public-cloud IAM use different mechanisms.

## 2. Offline permission exercise (fictional)
| Identity | Role | Permitted action | Company |
|---|---|---|---|
| Asha | Buyer | display/change purchase orders | 1000 |
| Ravi | Receiver | record goods receipt | 1000 |
| Meera | Invoice clerk | enter invoices | 1000 |
| Dev | Payment approver | approve payments | 1000 |
| Noor | Auditor | display only | 1000, 2000 |

Predict: Asha editing order in 2000: deny. Noor displaying in 2000: allow. Noor editing in 1000: deny. Meera approving payment: deny. Explain that these simplified decisions are not a substitute for actual SAP authorization objects, configuration and runtime checks.

## 3. Troubleshooting exercise
A legitimate user can open an app but cannot save a document for company 1000. Collect time, user, system/client, app/transaction, action and intended business scope. In authorized classic training, capture own SU53 promptly; it may show a recent failed check, not necessarily every missing permission. If permitted, an administrator may correlate an appropriately scoped authorization trace and role data. Compare approved access design; request a minimal correction with business owner approval and retest. Keep evidence of both successful permitted behavior and continued denial outside scope. Do not modify shared training roles.

## 4. Access lifecycle and SoD
Joiner: business approval, correct identity, least-privilege role and expiry for temporary access. Mover: remove obsolete entitlements as new responsibilities are approved. Leaver: revoke access and verify completion. Service identity: accountable owner, justified scope, secret/certificate handling and review. Separate procurement, receipt, invoice and payment approvals where business policy requires. Treat exceptions as documented, time-bound, reviewed risk decisions.

Deliver an access matrix, role request, denial diagnosis and a lifecycle diagram. Explain why SAP_ALL is not a normal resolution for a missing permission. For network identity concepts read [Authentication Concepts for the ABAP Platform](https://help.sap.com/docs/ABAP_PLATFORM_NEW/e815bb97839a4d83be6c4fca48ee5777/43758dcdc5236353e10000000a11466f.html?locale=en-US). 

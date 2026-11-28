# Genuine SAP sandbox security assessment workbook

**Status:** ready for an authorized instructor to execute; all runtime results pending. Never substitute production for a missing sandbox. Exact transaction availability depends on product, release, client and permissions. Ask a qualified SAP administrator to provide read-only evidence; do not modify profiles, roles, trust or data unless an approved change is part of the isolated lab.

## Before every lab
Record licensed system/edition, version, owner, scope, test identities, seeded data, maintenance window, recovery plan, evidence classification, allowed actions, stop conditions and review date. Abort if an operation reaches production, returns unrelated real data or causes unexpected instability.

| Lab | Task and expected result | Evidence / troubleshooting |
|---|---|---|
| G01 System inventory | Open approved System Status; reconcile SID, release, instance and client with inventory | Redacted version record; if absent ask Basis, do not infer |
| G02 Role review | Review approved PFCG/SUIM export against buyer/manager/auditor policy | Role/object/field matrix; if display denied request read-only report |
| G03 Authorization diagnostics | Perform one approved seeded allowed and denied action, then review SU53 or authorized scoped trace | Expected vs observed and trace context; a failure alone may be unrelated |
| G04 Baseline | Compare RZ11 effective settings with release-specific baseline; review persistent settings with owner | Value, instance, source, policy and exception; do not change settings |
| G05 RFC | Review redacted SM59 inventory and approved gateway security-policy evidence | Destination owner, purpose and least privilege; do not transmit arbitrary requests |
| G06 Fiori/OData | Use two approved identities on pre-seeded owned/unowned objects; check allowed/denied outcomes and state | HTTP response, business state and audit evidence; stop if unrelated data appears |
| G07 HANA | Review read-only grant and audit evidence with DBA, compare reporting role to policy | Effective privileges, tenant and evidence; no unauthorized write |
| G08 Patch | Compare exact component/release and relevant SAP Note correction status | Version, note, implementation evidence, regression criteria |
| G09 Audit | Ask owner to generate a benign approved event and verify it in configured audit log | Event/time/identity with secrets redacted; if missing inspect configuration with owner |
| G10 BTP / Cloud Connector | Review approved subaccount role and resource mapping evidence | Owner, identity, permitted resource, certificate and logs; no third-party probing |

## Per-lab workflow
1. Capture approved control requirement and relevant SAP guide/version.
2. Record baseline evidence without altering the system.
3. Execute only agreed benign tests using seeded records; capture positive and negative controls.
4. Compare expected and observed, mark pass/fail/unknown/not applicable and record evidence.
5. Clean up test artifacts, restore approved state and verify normal function.
6. Obtain independent instructor sign-off, then publish only sanitized, permission-cleared evidence.

Use [lab record template](../templates/lab-record.md), [component checklists](../checklists/README.md), [SAP Help](https://help.sap.com/), [SAP authorization concept](https://help.sap.com/docs/ABAP_PLATFORM_NEW/864321b9b3dd487d94c70f6a007b0397/7e2a132eaaab4b4dbbf78aa846a260b6.html).

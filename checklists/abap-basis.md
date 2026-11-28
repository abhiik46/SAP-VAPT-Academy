# ABAP / Basis assessment checklist

| ID | Control | Evidence to request |
|---|---|---|
| AB01 | Inventory and patch applicability | Component release, support package, kernel and relevant SAP Notes |
| AB02 | Account lifecycle | Redacted user inventory, joiner/mover/leaver process |
| AB03 | Least privilege and SoD | Role assignments, role design, approval records |
| AB04 | Privileged access | Emergency access workflow, time limits and audit |
| AB05 | Authentication | Approved password/SSO/SNC policy and effective configuration |
| AB06 | Profile settings | Version-matched baseline and effective parameter export |
| AB07 | HTTP service exposure | Approved service inventory and network access documentation |
| AB08 | Security logging | Audit configuration, retention and synthetic event evidence |
| AB09 | Change and transport | Approved route and change records, PROD restrictions |
| AB10 | Custom code | ATC/CVA or equivalent review results and developer validation |
| AB11 | Client controls | Client inventory and approved change policy |
| AB12 | Host security | OS patching, permissions and backup recovery evidence |

Relevant administrative interfaces may include SU01, SUIM, PFCG, RZ11, SICF, SM20 and SNOTE; confirm release-specific availability and read-only permissions. Do not run configuration changes from a checklist. Source: [SAP Help](https://help.sap.com/), [ABAP Platform fundamentals](https://learning.sap.com/courses/introducing-sap-abap-platform-fundamentals).

# Final SAP VAPT capstone — Orion Manufacturing (fictional)

**Duration:** 12 hours over six study sessions | **Prerequisites:** lessons 1–29 | **Environment:** synthetic documents and local authorization lab only.

## Engagement brief

Orion uses an S/4HANA QAS environment with Fiori, ABAP and HANA, and an integration with a BTP application. The fictional engagement sponsor authorizes review of the supplied evidence only. PRD, suppliers, cloud provider infrastructure, live networks and real financial records are excluded. No real systems or organizations are represented.

```mermaid
flowchart LR
 U[QAS test identities] --> F[Fiori / HTTP service]
 F --> A[ABAP QAS]
 A --> H[(HANA QAS)]
 B[BTP app, documented interface] --> C[Cloud Connector, design evidence]
 C --> A
 P[PRD excluded]
```

## Business policy
- Buyers may submit and view their own requests; independent managers may approve pending requests in their assigned organization, never their own.
- Reporting database identities may read approved reporting views but may not modify business data.
- Fictional company audit retention: 90 days. This is not a universal SAP requirement.
- Component version and approved correction evidence are required before declaring CVE applicability or closure.

## Deliverables
| Session | Work | Suggested time |
|---|---|---|
| 1 | Scope, RACI, inventory, stop criteria | 2h |
| 2 | Configuration and privilege assessment | 2h |
| 3 | Application authorization tests and state evidence | 2h |
| 4 | Vulnerability applicability and incident decisions | 2h |
| 5 | Executive and technical report with retest plan | 2h |
| 6 | Presentation, mock interview and peer review | 2h |

Read [evidence pack](evidence.md). Use repository templates for assets, tests, findings, patch and retest. Write your own report before reading the [model report](example-report.md).

## Marking rubric
Scope and business context 15; architecture/inventory 15; configuration and patch reasoning 20; application validation 20; reporting/remediation/retest 20; communication, ethical boundaries and evidence handling 10. Pass: 75/100, no fabricated evidence or out-of-scope activity. A successful capstone is not a live SAP penetration test or professional accreditation. Real supervised practice remains necessary.

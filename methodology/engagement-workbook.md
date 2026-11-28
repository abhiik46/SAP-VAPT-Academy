# SAP VAPT professional engagement workbook

Use as an original planning aid alongside [NIST SP 800-115](https://csrc.nist.gov/pubs/sp/800/115/final), SAP's [penetration testing guidance](https://www.sap.com/documents/2025/07/0cc27a05-147f-0010-bca6-c68f7e60039b.html), versioned SAP product guides and OWASP CBAS.

## 1. Pre-engagement
Obtain written approvals, named assets and exclusions, environments, business owner, test identities, synthetic data, maintenance windows, allowed methods, stop conditions, escalation and data handling. Confirm cloud provider permissions separately. No live production testing merely because a system is accessible.

## 2. Landscape and threat model
Inventory system/instance/client, component versions, network zones, identity providers, frontend/backend paths, integrations, database and operational dependencies. Identify confidential data, critical business operations, trust boundaries and expected roles. Mark unknowns.

## 3. Assessment design
| Area | Example evidence | Validation |
|---|---|---|
| Platform patching | Release and applicable SAP Note | Compare vendor applicability and correction status |
| Basis configuration | Effective parameters and approved baseline | Review version-specific control and exception |
| Business access | Roles, object ownership, expected operation | Positive/negative checks with seeded data |
| Web/API | Service inventory and identity | Scoped authorization and session checks |
| RFC/integration | Approved destination and policy evidence | Verify scope, owner and least privilege |
| HANA/BTP | Roles, network and trust design | Review approved evidence and tenant scope |

For each test: ID, objective, reference/version, required access, expected outcome, safe procedure, observed outcome, redacted evidence, status and cleanup. Stop if unexpected production impact occurs.

## 4. Example synthetic finding
Title: Buyer authorized to approve own purchase request (hypothetical). Business expectation: independent approval. Test evidence: fictional buyer account and seeded order; observed approval state changed despite expected denial. Risk: unauthorized procurement approval, conditional on workflow and downstream controls. Fix: enforce backend actor/ownership checks, review role design and add regression tests. Retest: buyer denied without state change; authorized manager succeeds within scope; audit records correlate. No CVE is asserted.

## 5. Closeout
Separate validated findings, hypotheses and unavailable evidence. Record technical severity only where a defensible scoring model applies; capture business impact, compensating controls, exploitation evidence and urgency independently. Provide owner, agreed due date, fix and retest. Preserve evidence securely, obtain acceptance and record residual risk. Use [finding template](../templates/finding.md), [test matrix](../templates/test-matrix.csv) and [standards crosswalk](standards-crosswalk.md).

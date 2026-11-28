# Model VAPT report — Orion Manufacturing

**Classification:** public synthetic exercise; not an actual engagement or real security finding.

## Executive summary
The fictional evidence-only QAS assessment identifies an independent-approval control failure, an excessive database privilege and audit retention below the fictional organization's policy. Connector resource scope and Java CVE applicability remain unverified. No real exploit, incident or production exposure is established. Prioritize procurement authorization and database privileges with business owners, then validate audit retention and collect missing applicability evidence.

## Scope and methodology
Only supplied synthetic QAS records and the optional local Python reference lab were reviewed. PRD, suppliers and live cloud infrastructure were excluded. Evidence was compared with the stated business policy and version-specific product documentation where available. Product versions are absent; no CVSS scores or SAP correction status are invented.

## Findings
| ID | Evidence | Classification | Proposed priority | Owner |
|---|---|---|---|---|
| F01 | A02 | Confirmed fictional self-approval | High | App owner |
| F02 | C01 | Confirmed fictional excessive write grant | High | DBA |
| F03 | C02 | Confirmed fictional retention mismatch | Medium | Basis |
| U01 | C03 | Unknown connector exposure | Evidence request | Cloud |
| U02 | V01, V02 | Unknown advisory applicability / patch status | Urgent verification | Basis |

Priorities are proposed for the exercise, not CVSS ratings. Confirm business criticality and exposure before applying to real assets.

### F01 — Independent approval control failure
Expected: buyer cannot approve own request. Observed: A02 shows approval and a synthetic state change. Impact: procurement approval may bypass required independent review; downstream payment impact has not been demonstrated. Remediate by enforcing backend identity, ownership, organization and workflow checks. Review role design. Retest with approved seeded data; A02 must be denied with no change, A03 must succeed, A04 must remain denied. Synthetic retest evidence meets these three criteria; no real closure is claimed.

### F02 — Excessive reporting database grant
Expected: read-only reporting. Observed: C01 includes a write grant. Impact: possible unauthorized data alteration, subject to effective privileges and connectivity. DBA should review effective grants and dependencies, approve removal or redesign, and demonstrate denied writes plus successful reporting. Status: open in the fictional scenario.

### F03 — Insufficient audit retention
Expected: 90 days under the fictional company policy. Observed: C02 documents 30 days. Impact: shorter investigative window than approved. Review capacity, legal obligations and applicable configuration; obtain authorized change and confirm effective retention. Status: open.

## Unverified items
U01: request effective connector mapping and compare with approved integration. U02: collect installed component/release and note evidence before determining CVE applicability; if applicable, assess exposure and whether incident response is warranted. A patch claim alone cannot rule out compromise.

## Closeout
Record owner decisions, approved changes, regression tests, residual risk and evidence limitations. Do not mark an unknown control as a confirmed vulnerability. In a real engagement, require authorized evidence, report sign-off and supervised technical validation.

# Lesson 13 — Planning an SAP VAPT engagement
**Time:** 2 hours | **Prerequisites:** lessons 1–12 | **Lab:** fictional manufacturer.

## Theory (40 min)
Vulnerability assessment identifies and evaluates weaknesses; penetration testing validates security impact within agreed boundaries. SAP environments often support financially critical workflows, so availability and data integrity are first-class concerns. A written rules-of-engagement document must specify named systems, clients, environments, permitted techniques, accounts, data, change windows, emergency contacts, exclusions and provider approvals. Read-only assessments and active validation require separate decisions. Do not infer permission from network access or from a general IT contract.

## Exercise (55 min)
The fictional client requests assessment of QAS Fiori, ABAP and one HANA tenant; PRD and supplier systems are excluded. Build an asset/scope matrix with owner, component, business process, approved evidence, test data, window, escalation and stop criteria. Identify dependencies and explicitly prohibit destructive tests, real payments and data extraction. Draft a risk-based sequence: documentation review, version verification, role tests on seeded records, reporting and retest. If a dependency is outside scope, ask the owner for approval rather than testing it.

## Assessment (20 min)
Explain scope versus inventory, why a cloud subscription is not testing permission, how to handle unplanned impact, and how to distinguish a hypothesis from a finding. Pass: scope includes all stated boundaries and at least four correct answers. Notes (5 min).

References: [NIST SP 800-115](https://csrc.nist.gov/pubs/sp/800/115/final), [OWASP CBAS](https://owasp.org/projects/core-business-application-security), [engagement workbook](../methodology/engagement-workbook.md).

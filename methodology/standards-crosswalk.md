# SAP VAPT standards crosswalk

This is an original illustrative mapping, not a certification or formal compliance determination. Use current, versioned source requirements; exact applicability depends on scope and edition.

| Reference | Role | SAP assessment mapping | Evidence |
|---|---|---|---|
| [SAP security guides and notes](https://help.sap.com/) | Product authority | ABAP/HANA/Java/BTP configuration and patches | Effective settings, component/version, applicable note |
| [SAP Security Baseline Template](https://userapps.support.sap.com/sap/support/knowledge/en/2253549) | Vendor baseline guidance | Classic landscape controls, subject to scope | Version-matched baseline and exceptions |
| [OWASP CBAS](https://owasp.github.io/www-project-core-business-application-security/) | Specialist community reference | SAP trust boundaries and assessment topics | Component-specific review plan |
| [OWASP WSTG](https://wstg.owasp.org/) | Web testing methods | Fiori and HTTP application tests | Test case, approved account, expected/observed outcome |
| [OWASP ASVS](https://owasp.org/projects/ASVS) | Verifiable application requirements | Custom SAP web and CAP security | Requirement ID/version, design and test evidence |
| [OWASP API Security](https://api-security.owasp.org/) | API risk awareness | OData and CAP authorization, API inventory | Role/action/object matrix and test result |
| [NIST SP 800-115](https://csrc.nist.gov/pubs/sp/800/115/final) | Assessment process guidance (2008) | Planning, execution, analysis and remediation | Written scope, assessment plan, findings, retest |
| [NIST SP 800-61 Rev.3](https://csrc.nist.gov/pubs/sp/800/61/r3/final) | Incident response risk management | SAP compromise preparation, detection, response and recovery | Incident playbook, preserved evidence and exercises |

## Example: a fictional SAP Fiori purchase approval
- Business control: buyers may not approve their own purchase request.
- SAP control: backend authorization plus object and workflow checks, even if Fiori hides the approval tile.
- OWASP mapping: access-control testing and verification; record the WSTG/ASVS version and precise references used in the engagement.
- NIST process: agreed scope, seeded accounts/records, documented tests and retest.
- Evidence: buyer denied with no state change; authorized approver succeeds within assigned scope; audit event checked.
- Outcome: pass, fail, unknown or not applicable. A role design conflict is not proof of an actual unauthorized transaction.

Never present OWASP Top 10 alone as complete SAP security coverage. Add native controls, business logic, integration, database, OS and cloud controls; the same control may map to multiple sources.

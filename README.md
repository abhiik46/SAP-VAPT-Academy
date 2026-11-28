# SAP VAPT Academy

**From zero SAP knowledge to supervised enterprise SAP security assessment.**

An independent, community-oriented educational project, not affiliated with SAP or OWASP. Study at your own pace; suggested schedule: two hours per day, six days per week.

## Start learning

| Level | Material |
|---|---|
| Beginner | [Lesson index — twelve introductory lessons](lessons/README.md) · [Glossary](GLOSSARY.md) |
| Study plan | [36-week roadmap](ROADMAP.md) · [Resource directory](RESOURCES.md) |
| Reference | [Transaction codes](reference/transaction-codes.md) · [Tools](reference/tools.md) |
| Foundation assessment | [Fictional manufacturer capstone](assessments/foundation-capstone.md) · [Security controls capstone](assessments/security-controls-capstone.md) |
| Practical training | [Laboratory tracks](labs/README.md) |
| Professional assessment | [Methodology](methodology/assessment.md) · [Component checklists](checklists/README.md) |
| Research | [Threat intelligence](threat-intelligence/README.md) · [Case studies](threat-intelligence/case-studies.md) · [Watchlist](threat-intelligence/watchlist.csv) |
| Templates | [Finding](templates/finding.md) · [Test matrix](templates/test-matrix.csv) · [Case study](templates/case-study.md) · [Patch worksheet](templates/patch-assessment.csv) |

## Foundation and security lessons

1. [ERP and architecture](lessons/01-erp-and-architecture.md)
2. [ECC and S/4HANA](lessons/02-ecc-s4hana-landscapes.md)
3. [SAP Basis](lessons/03-basis-system-client-instance.md)
4. [Networking and trust boundaries](lessons/04-networking-and-trust-boundaries.md)
5. [Fiori, Gateway and OData](lessons/05-fiori-gateway-odata.md)
6. [ABAP for security reviewers](lessons/06-abap-for-security.md)

7. [Identity and authentication](lessons/07-identity-and-authentication.md)
8. [Roles and authorization](lessons/08-roles-and-authorization.md)
9. [Business security and SoD](lessons/09-business-security-sod.md)
10. [Hardening and audit](lessons/10-hardening-and-audit.md)
11. [RFC and Gateway security](lessons/11-rfc-and-gateway-security.md)
12. [SAP vulnerability management](lessons/12-sap-vulnerability-management.md)

## Learning pathway

```mermaid
flowchart LR
 A[ERP and Basis] --> B[Architecture and ABAP]
 B --> C[Identity and configuration]
 C --> D[VAPT methodology]
 D --> E[HANA and BTP]
 E --> F[Threat research and capstone]
```

## Project status: v0.3

Twelve introductory lessons are published. The 36-week syllabus is a planned curriculum, not a finished course. Later modules, live SAP laboratory validation and external technical review are pending. Checklists are control objectives, not universal vendor requirements. Only test systems you own or are explicitly authorised to assess; follow product terms and provider approval requirements. No SAP binaries, credentials, live targets or weaponized payloads are included.

## Contribute

Read [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md), [research editorial standard](threat-intelligence/research-standard.md) and [changelog](CHANGELOG.md). Use the issue or PR template to propose corrections. Original documentation is licensed under [CC BY 4.0](LICENSE.md); explicitly MIT-marked original software is covered by [MIT](LICENSE-CODE.txt). Third-party resources retain their own licenses. See the [maintenance guide](MAINTAINERS.md) for review cadence and suggested settings.

Research snapshot: 2026-11-28. Verify versions and source availability before applying guidance.

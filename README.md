# SAP VAPT Academy

**From zero SAP knowledge to supervised enterprise SAP security assessment.**

An independent, community-oriented educational project, not affiliated with SAP or OWASP. Study at your own pace; suggested schedule: two hours per day, six days per week.

## Start learning

| Level | Material |
|---|---|
| Beginner | [Lesson index — six introductory lessons](lessons/README.md) · [Glossary](GLOSSARY.md) |
| Study plan | [36-week roadmap](ROADMAP.md) · [Resource directory](RESOURCES.md) |
| Foundation assessment | [Fictional manufacturer capstone](assessments/foundation-capstone.md) |
| Practical training | [Laboratory tracks](labs/README.md) |
| Professional assessment | [Methodology](methodology/assessment.md) · [Component checklists](checklists/README.md) |
| Research | [Threat intelligence](threat-intelligence/README.md) · [Case studies](threat-intelligence/case-studies.md) · [Watchlist](threat-intelligence/watchlist.csv) |
| Templates | [Finding](templates/finding.md) · [Test matrix](templates/test-matrix.csv) · [Case study](templates/case-study.md) |

## Foundation lessons

1. [ERP and architecture](lessons/01-erp-and-architecture.md)
2. [ECC and S/4HANA](lessons/02-ecc-s4hana-landscapes.md)
3. [SAP Basis](lessons/03-basis-system-client-instance.md)
4. [Networking and trust boundaries](lessons/04-networking-and-trust-boundaries.md)
5. [Fiori, Gateway and OData](lessons/05-fiori-gateway-odata.md)
6. [ABAP for security reviewers](lessons/06-abap-for-security.md)

## Learning pathway

```mermaid
flowchart LR
 A[ERP and Basis] --> B[Architecture and ABAP]
 B --> C[Identity and configuration]
 C --> D[VAPT methodology]
 D --> E[HANA and BTP]
 E --> F[Threat research and capstone]
```

## Project status: v0.2

Six introductory lessons are published. The 36-week syllabus is a planned curriculum, not a finished course. Later modules, live SAP laboratory validation and external technical review are pending. Checklists are control objectives, not universal vendor requirements. Only test systems you own or are explicitly authorised to assess; follow product terms and provider approval requirements. No SAP binaries, credentials, live targets or weaponized payloads are included.

## Contribute

Read [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md), [research editorial standard](threat-intelligence/research-standard.md) and [changelog](CHANGELOG.md). Use the issue or PR template to propose corrections. A license for original material is still to be selected by the maintainer. Third-party resources retain their own licenses.

Research snapshot: 2026-11-28. Verify versions and source availability before applying guidance.

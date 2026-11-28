# SAP VAPT Academy

**SAP VAPT (Vulnerability Assessment and Penetration Testing): from zero SAP knowledge to supervised enterprise SAP security assessment.**

An independent, community-oriented educational project, not affiliated with SAP or OWASP. Study at your own pace; suggested schedule: two hours per day, six days per week.

## Start learning

| Level | Material |
|---|---|
| Beginner | [Lesson index — 36 lessons](lessons/README.md) · [Glossary](GLOSSARY.md) |
| Courses and training | [Free-first learning path, Udemy, SANS, OWASP](learning/README.md) · [Official SAP courses](learning/sap-official.md) |
| Study plan | [36-week roadmap](ROADMAP.md) · [Resource directory](RESOURCES.md) |
| Career preparation | [30 interview questions](career/interview-questions.md) · [Competency matrix](learning/competency-matrix.md) |
| SAP vulnerability encyclopedia | [12 CVE articles and three weakness guides](vulnerabilities/README.md) |
| Advanced reference library | [Architecture, parameters, authorization, ABAP and cloud security](reference/README.md) |
| Reference | [Transaction codes](reference/transaction-codes.md) · [Tools](reference/tools.md) · [Source review](reference/source-review.md) |
| Foundation assessment | [Fictional manufacturer capstone](assessments/foundation-capstone.md) · [Security controls capstone](assessments/security-controls-capstone.md) · [Technical capstone](assessments/technical-capstone.md) · [Final enterprise capstone](assessments/final-capstone/README.md) |
| Practical training | [Laboratory tracks](labs/README.md) · [Runnable authorization lab](labs/01-authorization-model/README.md) · [SAP access paths](labs/sap-environments.md) · [CAP scaffold](labs/02-cap-authorization/README.md) · [Sandbox workbook](labs/sandbox-workbook.md) |
| Professional assessment | [Methodology](methodology/assessment.md) · [Component checklists](checklists/README.md) · [Standards crosswalk](methodology/standards-crosswalk.md) · [Engagement workbook](methodology/engagement-workbook.md) · [Incident response](methodology/incident-response.md) |
| Research | [Threat intelligence](threat-intelligence/README.md) · [Case studies](threat-intelligence/case-studies.md) · [Watchlist](threat-intelligence/watchlist.csv) · [Historical timeline](threat-intelligence/historical-timeline.md) · [Industry research](learning/industry-research.md) · [KEV review helper](tools/README.md) |
| Templates | [Finding](templates/finding.md) · [Test matrix](templates/test-matrix.csv) · [Case study](templates/case-study.md) · [Patch worksheet](templates/patch-assessment.csv) · [Asset inventory](templates/asset-inventory.csv) · [Retest register](templates/remediation-and-retest.csv) |

## Which learning track should I follow?

- New to SAP: begin with official ERP and ABAP Platform fundamentals, then one optional Udemy Basis course.
- Existing SAP administrator: focus on security, role evidence, OWASP methodology and component assessments.
- Existing penetration tester: learn Basis, ABAP, authorization and business processes before specialist research.
- Professional readiness: use the [competency matrix](learning/competency-matrix.md) and seek supervised practice on a genuine SAP sandbox.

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

## Technical assessment and advanced component lessons

13. [Engagement scope](lessons/13-engagement-scope.md)
14. [Asset and service inventory](lessons/14-asset-and-service-inventory.md)
15. [Configuration assessment](lessons/15-configuration-assessment.md)
16. [Web authentication and sessions](lessons/16-web-auth-session-security.md)
17. [OData and API security](lessons/17-odata-api-security.md)
18. [ABAP secure code review](lessons/18-abap-secure-code-review.md)
19. [HANA database security](lessons/19-hana-security.md)
20. [NetWeaver AS Java](lessons/20-netweaver-java.md)
21. [SAP edge and central services](lessons/21-sap-edge-and-central-services.md)
22. [BTP identity and governance](lessons/22-btp-identity-and-governance.md)
23. [Cloud Connector security](lessons/23-cloud-connector-security.md)
24. [CAP security](lessons/24-cap-security.md)

## Threat intelligence, reporting and professional capstone

25. [Threat intelligence](lessons/25-threat-intelligence.md)
26. [Incident response tabletop](lessons/26-incident-response.md)
27. [Validation and prioritization](lessons/27-validation-and-prioritization.md)
28. [Professional reporting](lessons/28-professional-reporting.md)
29. [Retesting and residual risk](lessons/29-retest-and-residual-risk.md)
30. [Capstone scope](lessons/30-capstone-scope.md)
31. [Capstone configuration review](lessons/31-capstone-configuration.md)
32. [Capstone application review](lessons/32-capstone-application.md)
33. [Capstone intelligence and patch plan](lessons/33-capstone-intelligence.md)
34. [Capstone report](lessons/34-capstone-report.md)
35. [Mock interview](lessons/35-mock-interview.md)
36. [Portfolio and peer review](lessons/36-portfolio-and-peer-review.md)

## Learning pathway

```mermaid
flowchart LR
 A[ERP and Basis] --> B[Architecture and ABAP]
 B --> C[Identity and configuration]
 C --> D[VAPT methodology]
 D --> E[HANA and BTP]
 E --> F[Threat research and capstone]
```

## Project status: v0.9 release candidate

36 introductory lessons, 12 CVE articles, three recurring weakness guides, an advanced technical library and ten genuine SAP sandbox exercise specifications are published. The local CAP development project scaffold is published but not executed. The website source is ready but Pages activation is unverified. Independent review and genuine runtime execution are required for stable v1.0; see [release gates](REVIEW.md). Earlier versions included curated external course pathways, industry studies, a synthetic authorization lab (11 previously tested cases), and a manual KEV catalog helper (5 locally passing synthetic fixture tests). A read-only CI workflow has been added; workflow execution is not yet verified. All planned topics now have introductory lesson material and a fictional final capstone; these two-hour lessons do not constitute 432 hours of finished instructional content. A weekly read-only KEV artifact workflow is configured, but its execution has not been verified. Monthly SAP Patch Day review remains manual. Genuine SAP laboratory validation, deeper weekly content, full resource-link verification and external technical review remain pending. Paid courses are linked, not reproduced or independently completed. Checklists are control objectives, not universal vendor requirements. Only test systems you own or are explicitly authorised to assess; follow product terms and provider approval requirements. No SAP binaries, credentials, live targets or weaponized payloads are included.

## Contribute

Read [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md), [research editorial standard](threat-intelligence/research-standard.md) and [changelog](CHANGELOG.md). Use the issue or PR template to propose corrections. Original documentation is licensed under [CC BY 4.0](LICENSE.md); explicitly MIT-marked original software is covered by [MIT](LICENSE-CODE.txt). Third-party resources retain their own licenses. See the [maintenance guide](MAINTAINERS.md) for review cadence and suggested settings, [technical review gate](REVIEW.md) and [website setup](WEBSITE.md).

Research snapshot: 2026-11-28. Verify versions and source availability before applying guidance.

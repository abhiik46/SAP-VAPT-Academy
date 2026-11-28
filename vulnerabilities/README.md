# SAP Vulnerability Encyclopedia

**Version 0.7 starter collection — reviewed 2026-11-28.** Twelve published CVE articles and three recurring vulnerability classes. This is a curated defensive learning reference, not a comprehensive CVE database, exploit collection or proof of live SAP testing. The CVE articles cite public primary/government sources; restricted full SAP Notes and all exact release applicability have not been independently reviewed.

## CVE case studies

| CVE | Component / weakness | Evidence status |
|---|---|---|
| [CVE-2020-6287 (RECON)](CVE-2020-6287.md) | AS Java missing authentication | KEV recorded by NVD |
| [CVE-2022-22536 (ICMAD)](CVE-2022-22536.md) | ICM HTTP processing | KEV added 2022-08-18 (NVD) |
| [CVE-2025-31324](CVE-2025-31324.md) | Visual Composer missing authorization | KEV added 2025-04-29 (NVD) |
| [CVE-2025-42999](CVE-2025-42999.md) | Visual Composer deserialization | KEV inclusion reported by Canadian Cyber Centre |
| [CVE-2025-42885](CVE-2025-42885.md) | HANA missing authentication | Advisory; exploitation unknown |
| [CVE-2025-42894](CVE-2025-42894.md) | Business Connector path traversal | Advisory; exploitation unknown |

| [CVE-2016-3976](CVE-2016-3976.md) | NetWeaver AS Java directory traversal | Exploitation status not checked |
| [CVE-2020-6201](CVE-2020-6201.md) | Commerce reflected XSS | Exploitation status not checked |
| [CVE-2025-42883](CVE-2025-42883.md) | ABAP Migration Workbench malware scanning | Exploitation status not checked |
| [CVE-2025-42875](CVE-2025-42875.md) | ICF authentication | Exploitation status not checked |
| [CVE-2025-42899](CVE-2025-42899.md) | S4CORE journal-entry authorization | Exploitation status not checked |
| [CVE-2025-42985](CVE-2025-42985.md) | BusinessObjects XSS | Exploitation status not checked |

## Recurring classes (not CVEs)
- [Authorization and business logic](authorization-and-business-logic.md)
- [RFC and Gateway configuration](rfc-and-gateway-configuration.md)
- [ABAP code security](abap-code-security.md)

## Suggested learning order
Read the relevant architecture lesson, study the root cause and boundary, then fill the fictional asset applicability and evidence worksheet. Review vendor correction and incident guidance. Distinguish a patch from compromise assessment. Write a short finding or research brief; do not claim a real vulnerability without evidence.

## Extend the encyclopedia
Use [case study template](../templates/case-study.md), [research editorial standard](../threat-intelligence/research-standard.md), [authorization object reference](../reference/authorization-objects.md), and [source review checklist](../reference/source-review.md). Do not include live targets or secrets. Record disclosure, review and observation dates separately.

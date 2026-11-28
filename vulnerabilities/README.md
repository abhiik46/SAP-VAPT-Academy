# SAP Vulnerability Encyclopedia

**Version 0.7 starter collection — reviewed 2026-11-28.** Six published CVE articles and three recurring vulnerability classes. This is a curated defensive learning reference, not a comprehensive CVE database, exploit collection or proof of live SAP testing. The CVE articles cite public primary/government sources; restricted full SAP Notes and all exact release applicability have not been independently reviewed.

## CVE case studies

| CVE | Component / weakness | Evidence status |
|---|---|---|
| [CVE-2020-6287 (RECON)](CVE-2020-6287.md) | AS Java missing authentication | KEV recorded by NVD |
| [CVE-2022-22536 (ICMAD)](CVE-2022-22536.md) | ICM HTTP processing | Disclosed; current KEV not checked here |
| [CVE-2025-31324](CVE-2025-31324.md) | Visual Composer missing authorization | KEV inclusion reported by Canadian Cyber Centre |
| [CVE-2025-42999](CVE-2025-42999.md) | Visual Composer deserialization | KEV inclusion reported by Canadian Cyber Centre |
| [CVE-2025-42885](CVE-2025-42885.md) | HANA missing authentication | Advisory; exploitation unknown |
| [CVE-2025-42894](CVE-2025-42894.md) | Business Connector path traversal | Advisory; exploitation unknown |

## Recurring classes (not CVEs)
- [Authorization and business logic](authorization-and-business-logic.md)
- [RFC and Gateway configuration](rfc-and-gateway-configuration.md)
- [ABAP code security](abap-code-security.md)

## Suggested learning order
Read the relevant architecture lesson, study the root cause and boundary, then fill the fictional asset applicability and evidence worksheet. Review vendor correction and incident guidance. Distinguish a patch from compromise assessment. Write a short finding or research brief; do not claim a real vulnerability without evidence.

## Extend the encyclopedia
Use [case study template](../templates/case-study.md), [research editorial standard](../threat-intelligence/research-standard.md), [authorization object reference](../reference/authorization-objects.md), and [source review checklist](../reference/source-review.md). Do not include live targets or secrets. Record disclosure, review and observation dates separately.

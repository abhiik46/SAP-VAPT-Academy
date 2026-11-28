# Historical SAP vulnerability and attack research timeline

This is a selective educational timeline, not an exhaustive attack count. No public exploit instructions are included. Verify current KEV and SAP Note applicability separately.

| Year | Event | Evidence status and lesson |
|---|---|---|
| 2020 | RECON — CVE-2020-6287, NetWeaver AS Java | Disclosure and publicly reported subsequent scanning/attack research. Study authorization and patch applicability. [NVD](https://nvd.nist.gov/vuln/detail/CVE-2020-6287), [Onapsis 2021 study](https://onapsis.com/resources/reports/active-cyberattacks-mission-critical-sap-applications/) |
| 2021 | SAP / Onapsis active cyberattack study | Researchers report observed exploit attempts; not a count of unique confirmed victims. Study detection and exposure management. [Study](https://onapsis.com/resources/reports/active-cyberattacks-mission-critical-sap-applications/) |
| 2022 | ICMAD — CVE-2022-22536, ICM | CERT-EU initial advisory reported no observed ongoing exploitation at that time. This is historical, not current status. Study HTTP processing boundaries and patching. [CERT-EU](https://cert.europa.eu/publications/security-advisories/2022-011/) |
| 2025 | NetWeaver CVE-2025-31324 / CVE-2025-42999 | Government and industry advisories document serious exploitation risk and campaign research. Study authorization, unsafe deserialization, patching and compromise assessment. [Canadian Cyber Centre](https://www.cyber.gc.ca/en/alerts-advisories/vulnerabilities-impacting-sap-netweaver-cve-2025-31324-cve-2025-42999) |
| 2026 | Days to Zero research | Vendor and threat-intelligence provider research on changes in SAP-relevant threat activity. Study source definitions and time-to-remediation. [Research summary](https://onapsis.com/blog/days-to-zero-sap-threat-report-2026/) |

## Investigation questions
Which component was affected? What was known when the advisory was published? What is the distinction between public proof-of-concept, scanning, exploitation and confirmed compromise? Which business process may be affected? What evidence would verify patching and rule out persistent compromise? Do not conclude that a system is safe merely because a patch was applied.

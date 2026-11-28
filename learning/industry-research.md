# SAP cybersecurity industry research library

Reviewed: 2026-11-28. Read primary sources, not just summaries. Reports use different populations, methods and time periods; observed attempts are not equivalent to confirmed victim organizations. Vendor-sponsored reports can be useful but should be corroborated.

| Publication / source | Date | What to study | Exercise |
|---|---|---|---|
| [SAP / Onapsis Active Cyberattacks on Business-Critical SAP Applications](https://onapsis.com/resources/reports/active-cyberattacks-mission-critical-sap-applications/) | 2021 | Observed targeting and patch urgency | Design a patch intake and exposure review workflow |
| [CERT-EU RECON advisory](https://cert.europa.eu/publications/security-advisories/2020-034/) and [NVD CVE-2020-6287](https://nvd.nist.gov/vuln/detail/CVE-2020-6287) | 2020 | AS Java authorization and disclosure timeline | Compare exact CVE identifiers and component versions |
| [CERT-EU ICM advisory](https://cert.europa.eu/publications/security-advisories/2022-011/) | 2022 | HTTP processing and affected infrastructure | Draw proxy/ICM trust boundaries; document patch plan |
| [CERT-In SAP product advisory](https://www.cert-in.org.in/s2cMainServlet?VLCODE=CIAD-2023-0011&pageid=PUBVLNOTES02) | 2023 | Indian government reporting and broad vulnerability categories | Map advisory components to a fictional inventory |
| [Onapsis / SAPinsider SAP Cybersecurity Threats and Challenges](https://onapsis.com/resources/reports/2025-cybersecurity-threats-and-challenges-to-sap-systems/) | 2025 | Survey-reported exposure, cloud risks, data protection | Distinguish survey responses from observed attacks |
| [Canadian Cyber Centre NetWeaver advisory](https://www.cyber.gc.ca/en/alerts-advisories/vulnerabilities-impacting-sap-netweaver-cve-2025-31324-cve-2025-42999) | 2025 | Real-world NetWeaver vulnerabilities and response | Compare disclosure, remediation and compromise assessment |
| [Onapsis executive overview of 2025 SAP zero-days](https://onapsis.com/resources/datasheets/critical-zero-day-sap-vulnerabilities-under-active-global-exploitation/) | 2025 | Incident risk and limits of patching after compromise | Define incident investigation and evidence requirements |
| [Mandiant M-Trends 2026](https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026) | 2026 | Incident-response trends and enterprise risk | Compare broader incident observations to SAP-specific reports |
| [Onapsis / Recorded Future Days to Zero](https://onapsis.com/blog/days-to-zero-sap-threat-report-2026/) | 2026 | SAP-related threat activity and accelerated risk | Review methodology; do not equate threat documents with successful incidents |

## Research communities and conferences
- [OWASP CBAS](https://owasp.github.io/www-project-core-business-application-security/): community project index and research.
- [SAP Pentest Playbook](https://github.com/SecuritySilverbacks/sap-pentest-playbook): upstream specialist reference.
- [Onapsis SAP vulnerability research](https://onapsis.com/security-advisories/affected-system/sap/): advisory archive.
- [TROOPERS 2023 SAP penetration-testing training](https://troopers.de/troopers23/trainings/whufjd/): historical specialist syllabus.
- [SAP Community](https://community.sap.com/): product administration and developer discussions.
- [LinkedIn OWASP CBAS community announcement](https://www.linkedin.com/posts/waseemajrab_owasp-activity-7490315804949905410-Q2AU): example of community activity; past event, not a current invitation.
- [Reddit SAP cybersecurity discussion](https://www.reddit.com/r/SAP/comments/11leqcc/): community learning suggestions from previous research; not authority for security configuration.

## Study method
For each paper, record publisher, date, source type, scope, data collection method, product, root cause, affected versions, confirmed/reported exploitation status, defensive lessons, uncertainty, and references. Do not publish copied figures or paywalled material. Record observations in [case study template](../templates/case-study.md). Never infer geographic prevalence or a victim identity from incomplete reporting.

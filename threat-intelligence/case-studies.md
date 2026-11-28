# Selected case studies (not an exhaustive incident history)
## 2025 NetWeaver AS Java / Visual Composer
CVE-2025-31324 and CVE-2025-42999 were associated with reported real-world exploitation. Study the missing authorization and unsafe deserialization classes, internet exposure, patch urgency, compromise assessment and business continuity. ReliaQuest published its initial investigation in April 2025. Sources: [ReliaQuest](https://reliaquest.com/blog/threat-spotlight-reliaquest-uncovers-vulnerability-behind-sap-netweaver-compromise/), [Canadian Cyber Centre](https://www.cyber.gc.ca/en/alerts-advisories/vulnerabilities-impacting-sap-netweaver-cve-2025-31324-cve-2025-42999).
## NetWeaver Enterprise Portal exploitation report
CVE-2025-42884 was reported actively exploited by Onapsis in November 2026, with KEV inclusion reported. Study why lower base severity does not guarantee low operational risk. Direct CISA page fetch was blocked in the original research; cross-check the catalog. Sources: [Onapsis](https://onapsis.com/blog/cve-2025-42884-sap-netweaver-jndi-injection-rce/), [SAP 2025 bulletins](https://support.sap.com/en/my-support/knowledge-base/security-notes-news/bulletin-2025.html).
## Message Server advisory
CVE-2026-58240: Onapsis reported a critical vulnerability and stated that it had not observed in-the-wild exploitation as of its advisory. Do not classify it as a confirmed attack solely because it is critical. Source: [Onapsis](https://onapsis.com/blog/s4get-cve-2026-58240-sap-message-server-threat-advisory/).

Exercise: create a fictional component inventory, determine applicability using the vendor notes, write mitigation, evidence and monitoring requirements. Do not attempt exploit reproduction on real systems.

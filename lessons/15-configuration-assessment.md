# Lesson 15 — Evidence-based SAP configuration assessment
**Time:** 2 hours | **Lab:** fictional baseline worksheet.

## Theory (40 min)
A configuration audit compares effective settings with approved requirements for the exact product/release. Separate persistent settings from runtime values, inheritance and exceptions. SAP notes and baseline documentation may require support entitlement. Do not copy generic hardening values across versions or treat unsupported controls as failed. A good finding has a requirement, observed state, evidence, applicability and impact.

## Exercise (55 min)
Synthetic policy: audit retention must be 90 days (fictional organization requirement, not a universal SAP standard); evidence shows 30 days. Identify a confirmed policy mismatch. A second record has no evidence; mark unknown. A third control applies to AS Java but the inventory contains only ABAP; mark not applicable. Document owner-approved exceptions and expiry, then write a retest plan. Use the [ABAP checklist](../checklists/abap-basis.md) and [finding template](../templates/finding.md).

## Assessment (20 min)
Distinguish configuration and vulnerability assessment; policy and vendor default; runtime and persistent settings; missing evidence and failure; approved exception and fix. Pass 4/5. Notes 5 min.
References: [SAP Security Baseline Template](https://userapps.support.sap.com/sap/support/knowledge/en/2253549), [ABAP auditing and logging](https://help.sap.com/docs/ABAP_PLATFORM_NEW/621bb4e3951b4a8ca633ca7ed1c0aba2/8aa8b5386f64b555e10000009b38f8cf.html?version=202310.000).

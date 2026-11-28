# Threat intelligence editorial standard

Every published case should distinguish disclosure date, exploitation observation date, source publication date and last verification date. Never label a vulnerability exploited solely because an exploit exists or its CVSS is high.

## Evidence levels
- Confirmed: primary official or incident-response evidence supports the claim.
- Reported: credible researcher reports exploitation; attribution or scope may be uncertain.
- Advisory only: vulnerability disclosed, no exploitation evidence in cited sources.
- Unknown: insufficient evidence. Do not interpret unknown as no exploitation.

## Monthly review
1. Read [SAP Security Notes](https://support.sap.com/en/my-support/knowledge-base/security-notes-news.html).
2. Check affected versions and correction notes; flag support-login restrictions.
3. Cross-reference [CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog), [NVD](https://nvd.nist.gov/) and original incident research.
4. Capture CVSS version/vector and date if available. Record EPSS separately; it is a model estimate, not incident evidence.
5. Describe root cause, exposure conditions, business risk, mitigations, detection ideas and retest evidence. Avoid publishing live targets, sensitive logs or weaponized payloads.
6. Obtain peer review and update the watchlist; preserve corrections and source links.

Use [case template](../templates/case-study.md). If geographic or victim scope is not reported, say unknown rather than speculating.

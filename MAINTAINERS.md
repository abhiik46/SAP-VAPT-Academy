# Maintenance guide

## Publishing cadence (manual)
- Weekly: review broken links, incoming issues and exploitation reports.
- Monthly: review SAP Security Patch Day and update the watchlist with primary references.
- Quarterly: review lesson accuracy, release-specific documentation and laboratory access terms.
- Before any new version: check navigation, evidence labels, licensing, source confidence, and changes to lab status.

## Recommended repository settings
Description: Free SAP security and VAPT learning roadmap, labs, checklists and threat intelligence.
Topics: sap, sap-security, sap-vapt, penetration-testing, cybersecurity, abap, sap-hana, sap-fiori, sap-btp, vulnerability-assessment, threat-intelligence, ethical-hacking, owasp, security-research, vulnerability-management.
Enable Discussions in repository Settings > General > Features if desired. Set up a private vulnerability reporting route; do not ask contributors to post sensitive findings in public issues. Protect main and require review when maintainers are available. Do not enable required checks before they exist.

These settings are proposed, not verified as enabled. A manual [KEV catalog review helper](tools/README.md) is available; a weekly read-only KEV workflow has been configured; execution is not verified. It produces review artifacts only and does not automatically alter the curated watchlist. SAP Patch Day remains a manual review. A read-only CI workflow for local educational tests has been added; verify Actions results before reporting CI success.

## Stable v1.0 gate
Use [REVIEW.md](REVIEW.md) and the technical-review issue form. Do not claim peer review, genuine runtime execution or Pages deployment until evidence exists. See [website setup](WEBSITE.md).

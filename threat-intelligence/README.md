# Threat intelligence watchlist
Start with SAP Patch Day, CISA KEV, NVD/CVE.org, Onapsis research, CERT-In and other national CERTs. Distinguish reported exploitation, verified KEV listing, public advisory only, and unknown status. Do not confuse CVSS, EPSS and actual exploitation. Never publish live targets or victim identifiers.

Update weekly: record disclosure date, observed-exploitation date if public, component, affected versions, note, source, last checked, evidence level, impact, mitigation, detection and owner. Use the CSV as a starter. Validate versions against SAP notes; some require a support login.

## Scheduled KEV review (v0.6)
A [weekly read-only workflow](../.github/workflows/kev-review.yml) is configured to download the public CISA catalog and produce a SAP-filtered CSV artifact. Execution has not been verified. Use the output as a review queue, not as an asset-level finding or an exhaustive SAP vulnerability feed. Monthly SAP Patch Day review is manual. See [tool instructions](../tools/README.md) and [source review](../reference/source-review.md).

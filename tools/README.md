# SAP KEV review queue
This MIT-licensed Python utility filters the official CISA Known Exploited Vulnerabilities JSON catalog to entries whose vendorProject equals SAP (case-insensitive). It does not scan systems, fetch remote data, or modify repository files.

1. Download the JSON catalog from [CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) and save as kev.json.
2. In this tools directory, run:
```sh
python sap_kev.py kev.json > sap-kev.csv
python -m unittest -v
```
3. Compare the review queue with SAP security notes and approved asset inventory. Record version applicability, correction status and research references in the watchlist.

Five unit tests passed locally with Python 3.13.5 using synthetic fixtures. Live catalog ingestion was not tested in this version. Exact vendor filtering may miss related products listed under another vendor. CISA due dates apply to the relevant US federal directive scope; they are not universal deadlines. Absence from KEV is not proof of safety. This is a manually run helper, not an automatically scheduled feed. Review CSV data before distributing it.

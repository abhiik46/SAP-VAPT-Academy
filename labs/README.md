# Laboratory tracks
- Track A: local CAP Bookshop, synthetic data, mock users and local HTTP. Follow official CAP getting-started and authorization tutorials in RESOURCES.md. This is SAP application development technology, not a full S/4HANA or NetWeaver installation.
- Track B: licensed employer/partner sandbox or SAP practice system, subject to explicit security-testing authorisation. Use read-only configuration reviews initially. SAP learning practice access is not automatic permission to pentest.
- Track C: fictional evidence analysis for ABAP, HANA, RFC and SAProuter until Track B is available.

Check current official SAP developer trial availability and licensing; never use unofficial mirrors. BTP cloud trials are not blanket permission for active testing.

## Local CAP exercise
1. Read official CAP getting-started and Bookshop guides. Install supported Node.js and CAP tooling per current documentation. Run the sample locally, using only synthetic data and local loopback / an isolated VM.
2. Follow the authorization tutorial and define mock users for reader and administrator. Make a matrix of permitted and prohibited actions.
3. With the two test identities, verify allowed reads and denied writes using the official test framework. Record expected and actual results and status codes. Review service annotations and repeat after correcting any policy errors.
4. Stop the local service. Remove test data. Document the version and configuration in your report.

This exercise is a guide, not a tested deployment. Do not port-forward or expose it to the Internet. For SAP-hosted services consult the current product-specific approval process.

## Runnable local prerequisite lab
[Lab 01 — Synthetic purchase-order authorization](01-authorization-model/README.md): 11 unit tests passed in Python 3.13.5. No SAP runtime or network access. This is not verification of genuine SAP authorization behavior.

## Expanded lab collection
- [Genuine SAP access and installation paths](sap-environments.md): BTP ABAP, Learning Hub and licensed isolated systems. New ABAP Cloud Developer Trial downloads ended November 17, 2026; do not use unofficial images.
- [Lab 02 — actual SAP CAP framework project scaffold](02-cap-authorization/README.md): local mock users and seeded read-only OData tests. Runtime not tested; expected results only.
- [Genuine SAP sandbox workbook](sandbox-workbook.md): ten authorized exercises requiring an appropriate licensed environment and instructor. Runtime validation pending.
- [Lab execution record](../templates/lab-record.md): required to distinguish synthetic exercises from genuine SAP execution.

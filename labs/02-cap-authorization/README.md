# Lab 02 — Genuine SAP CAP development framework: local role checks

**Status:** source scaffold published, not runtime-tested. This uses SAP's actual CAP framework when dependencies are installed; it is not a full SAP S/4HANA, HANA or ABAP system. The dependencies target CAP 9 and SQLite 2; compatibility and availability must be verified against the official documentation and locked at first successful execution. No installation was performed here.

## Setup
Use an isolated local VM with no public exposure, a supported Node.js version for CAP 9 and npm. Copy this directory, review package.json and install dependencies from the official npm registry using npm install. Do not expose mock identities to a network. Start with npm start; read the service URL printed by CAP. If the command or dependency versions fail, stop and consult official CAP getting-started guidance rather than installing random versions. Record npm ls and node --version. Keep the generated lockfile for reproducibility after validation.

## Controlled read-only tests
Use the printed local service URL, e.g. http://localhost:4004/odata/v4/review, if that is the actual route. Use only local demo identities supplied in package.json. With a browser or local HTTP client, request the Orders and ReviewQueue collections under each identity. Do not send requests to SAP-hosted or third-party systems.

| Test | Identity | Collection | Expected |
|---|---|---|---|
| CAP01 | learner | Orders | Allowed, two seeded rows |
| CAP02 | learner | ReviewQueue | Denied |
| CAP03 | reviewer | ReviewQueue | Allowed |
| CAP04 | anonymous | Orders | Authentication required |
| CAP05 | reviewer | Orders | Allowed |

These are expected results, not observed outputs. Inspect response body as well as status, use separate sessions to avoid cached basic authentication, and record runtime version and actual outcome. If anonymous access succeeds, stop and inspect the effective local auth configuration; do not deploy. The local demo passwords are intentionally synthetic and must never be used for a real account.

## Extend and clean up
Explain service-level authentication versus entity-level role restriction. Propose a separate object-level access test in a future exercise. This sample uses read-only projections and does not model transactional workflow, production identity, multi-tenancy, concurrency or HANA. Stop the process and remove local artifacts when finished; no cloud resources are created.

References: [CAP authentication](https://cap.cloud.sap/docs/node.js/authentication), [CAP authorization](https://cap.cloud.sap/docs/guides/security/authorization), [CAP getting started](https://cap.cloud.sap/docs/get-started/).

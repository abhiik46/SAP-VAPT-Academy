# Lesson 2 — ECC, S/4HANA and SAP landscapes
**Duration:** 2 hours | **Prerequisite:** Lesson 1 | **Lab:** fictional evidence, no SAP login required.

## Understand the products (35 min)
ECC is the ERP Central Component within SAP ERP. An ECC landscape can use several supported database technologies, depending on release. S/4HANA is a newer ERP product that runs on SAP HANA and uses an ABAP application layer. HANA is not itself an ERP application. Fiori is a user experience; it does not replace the backend authorization model. An S/4HANA deployment can still use SAP GUI for supported functions. Cloud public edition, private edition and on-premises have different operational responsibilities and available interfaces.

| Question | ECC | S/4HANA |
|---|---|---|
| Database | Depends on supported stack | HANA |
| User experience | Often GUI; web interfaces possible | Fiori and supported GUI depending on edition |
| Security scope | ABAP, host, database, integrations | ABAP, HANA, Fiori/OData, integrations; edition-dependent |

## Landscape (25 min)
DEV is for changes, QAS for verification, PRD for business operation. A transport is a controlled mechanism for moving changes. Production should restrict direct development changes and separate approval from implementation. A transport route is not necessarily a network connection that is safe to trust universally.

```mermaid
flowchart LR
 D[DEV: develop] -->|Approved transport| Q[QAS: test]
 Q -->|Approved release| P[PRD: operate]
 O[Change owner] --> Q
 A[Independent approver] --> P
```

## Exercise (40 min)
Fictional inventory: E01 ECC DEV, E02 ECC QAS, E03 ECC PRD, S01 S/4HANA PRD with Fiori and HANA. Fill a table with product, environment, database (unknown unless supplied), owner, interfaces, criticality and evidence source. Do not infer versions or exposure. Flag a proposed shared developer account across DEV and PRD; recommend distinct identities and approved deployment.

## Assessment (15 min)
1. Can ECC use databases other than HANA? 2. Does Fiori replace backend checks? 3. Why separate change approval and deployment? 4. Does cloud edition determine what you can assess? 5. Why record unknown database version rather than guess?
Answers: 1 yes, supported stack dependent; 2 no; 3 prevent unauthorized changes; 4 yes, ownership and permitted interfaces vary; 5 applicability requires evidence. Pass 4/5. Record mistakes (5 min).
Reference: [SAP architecture](https://learning.sap.com/courses/introducing-sap-abap-platform-fundamentals/discussing-the-sap-three-tier-client-server-architecture).

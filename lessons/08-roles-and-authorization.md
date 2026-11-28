# Lesson 8 — Roles and authorization objects
**Duration:** 2 hours | **Lab:** fictional access matrix.

## Theory (40 min)
Classic SAP ABAP authorization checks evaluate objects and field values relevant to a requested operation. PFCG maintains roles and generated profiles. A role can combine menu entries and authorization data. SU01 administers users; SUIM supports reporting; SU53 and authorization traces help diagnose access-check failures, with limitations depending on context. A transaction-start permission does not by itself authorize every action within a transaction.

```mermaid
flowchart LR
 U[User] --> R[Assigned role]
 R --> P[Generated authorization profile]
 P --> O[Authorization object and fields]
 O --> C[Application authorization check]
 C --> D{Allowed?}
 D -->|Yes| A[Business action]
 D -->|No| N[Deny]
```
Conceptual view of classic ABAP; cloud editions differ.

## Exercise (55 min)
Create role rows for buyer, purchasing manager and auditor. For synthetic purchase orders, buyer may create and read their own request; manager may approve requests in assigned scope; auditor reads approved records but cannot modify them. Write six positive and negative access tests. Use a fictional object PURCHASE with fields ACTION and ORG (not a real SAP object). Explain why a menu screenshot is insufficient evidence. In a genuine authorised sandbox, ask an administrator for a redacted role export and compare against the approved matrix.

## Assessment (20 min)
Define role, profile, object and field; distinguish SU53 from proof that all checks pass; explain organizational scoping; distinguish transaction start from business authorization. Pass 4/5. Notes 5 min.
References: [SAP authorization terminology](https://learning.sap.com/courses/exploring-the-authorization-concept-for-sap-s-4hana-and-sap-business-suite/explaining-elements-and-terminology-of-the-abap-authorization-concept), [user administration](https://learning.sap.com/courses/exploring-the-authorization-concept-for-sap-s-4hana-and-sap-business-suite/maintaining-access-control-and-user-administration).

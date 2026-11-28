# Lab 01 — Purchase-order authorization regression tests

**Level:** beginner | **Time:** 45–60 min | **Requirements:** Python 3.10+ | **Cost:** free.

This is a synthetic policy model, not ABAP, Fiori, CAP or a real SAP instance. It teaches how to turn SAP business access requirements into repeatable positive and negative test cases. The reference implementation was executed locally with Python 3.13.5: all 11 tests passed. It performs no network operations or real transactions.

## Run
Download role_lab.py to a local folder and run:
```bash
python role_lab.py
```
Expected: 11 tests, OK. On some systems use python3 or py.

## Business rules
A buyer reads their own orders. A manager reads orders in their organization and approves pending orders they do not own. An auditor reads approved orders in their organization. Anonymous, cross-organization, unknown actions and repeat approvals are denied. The model checks permission only; it does not persist approval state or model authentication, concurrency or SAP role internals.

## Exercise
1. Read the role and organization policy. Predict the result of each test before running it.
2. Record test ID, rule, synthetic identity, expected result and actual result.
3. Add a test proving an unknown role is denied; add a test for a manager reading their own order.
4. Write a report explaining why authorization must be enforced at the service/backend, not just hidden in a UI.
5. Map the conceptual tests to an approved future SAP Fiori/OData environment, including expected response content, state and audit evidence.

## Completion
Explain role-based vs object-level authorization, segregation of duties and default denial. Save only synthetic results. Delete local test files if desired. No server setup or SAP license is required. See [OWASP API Security](https://api-security.owasp.org/) and [SAP authorization course](https://learning.sap.com/courses/exploring-the-authorization-concept-for-sap-s-4hana-and-sap-business-suite). Original Python code is MIT-licensed.

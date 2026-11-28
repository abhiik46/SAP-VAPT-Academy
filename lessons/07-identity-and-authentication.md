# Lesson 7 — SAP identity and authentication
**Duration:** 2 hours | **Prerequisite:** foundations | **Lab:** synthetic identity inventory.

## Theory (40 min)
Authentication establishes identity; authorization determines permitted actions. Classic AS ABAP has different user types for interactive and noninteractive scenarios, including dialog, system, communication, service and reference users. These are not interchangeable; reference users are not ordinary logon identities. Exact logon restrictions depend on release and configuration. User records and role assignments are client-specific in classic ABAP.

SSO is a user experience and federation design, not a blanket security guarantee. SNC protects supported SAP communication; TLS protects HTTP transport. Check identity-provider trust, certificate lifecycle, session management and recovery. Service accounts need accountable owners, least privilege and credential management suitable for integrations.

## Exercise (55 min)
A fictional landscape has a buyer (dialog), batch processing identity, supplier integration identity, emergency support identity and departed employee. For each, record intended use, owner, login method, role, lifecycle evidence and review date. Mark any missing evidence as unknown. Propose time-limited emergency access and revocation of obsolete access; do not change accounts yourself.

## Assessment (20 min)
Explain authentication vs authorization; why service accounts should not be used by staff for everyday login; why SSO does not replace authorization; what distinguishes TLS and SNC; and why client scope matters. Pass 4/5. Final 5 min: notes.

Reference: [SAP user authorizations](https://learning.sap.com/courses/technical-implementation-and-operation-i-of-s-4hana-and-sap-business-suite/maintaining-user-authorizations-with-roles-and-profiles).

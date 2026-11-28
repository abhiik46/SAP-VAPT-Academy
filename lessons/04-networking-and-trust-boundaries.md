# Lesson 4 — SAP networking and trust boundaries
**Duration:** 2 hours | **Lab:** fictional network, read-only.

## Learn (40 min)
A firewall limits network connections; TLS protects transport confidentiality and integrity when configured and validated correctly. SNC protects supported SAP communication scenarios; it is not a substitute for application authorization. A reverse proxy may terminate HTTPS and establish a separate protected backend connection. SAProuter supports SAP network routing; it is not identical to an HTTP reverse proxy. Trust relationships and application service accounts need their own review.

Do not infer services from port numbers alone. Obtain instance configuration and approved flow documentation. Internet-facing does not automatically mean vulnerable, and internal does not mean safe.

## Exercise (55 min)
Fictional flows: employee network → Fiori reverse proxy → ABAP HTTP service → HANA; approved integration host → RFC Gateway; admin workstation → administration network. Draw zones. For each flow specify business purpose, source/destination owner, encryption, identity, logging, firewall approval and evidence. Mark unknown fields. Propose removing an undocumented direct employee-to-database path only after owner confirmation and change approval.

## Assessment (20 min)
1. Is TLS an authorization control? 2. Why check backend encryption? 3. Why is a firewall allow rule not proof of legitimate application access? 4. What distinguishes SAProuter from Web Dispatcher? 5. Why check actual configured services?
Answers: no; separate hop; application identity/permissions matter; SAP routing versus HTTP proxy; port assumptions can be wrong. Pass 4/5. Final 5 min record gaps.
References: [SAP Help](https://help.sap.com/), [OWASP CBAS](https://owasp.org/projects/core-business-application-security).

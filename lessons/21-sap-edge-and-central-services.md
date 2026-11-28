# Lesson 21 — SAProuter, Web Dispatcher, ICM and central services
**Time:** 2 hours | **Lab:** fictional network review.

## Theory (40 min)
SAProuter mediates SAP network connections according to configured routing policy. Web Dispatcher handles HTTP(S) traffic routing to SAP backend systems. ICM supports internet communication in application-server environments. Message server supports central communication and application-server coordination. These components have different purposes and trust boundaries; they are not interchangeable. Assess service exposure, network segmentation, version applicability, TLS or relevant transport protection, approved routing and observability.

## Exercise (55 min)
Draw a fictional browser-to-proxy-to-ICM flow and separate administration/integration flows. Mark owners, approved source/destination, encryption, routing rationale and log sources. Compare a hypothetical undocumented path with the approved flow matrix; flag it for verification rather than assume compromise. Identify what evidence would establish patch applicability and effective access policy. Review [network checklist](../checklists/rfc-network.md).

## Assessment (20 min)
Distinguish the four components; explain why frontend TLS does not prove backend encryption, why exposure needs business context, and why central service changes require regression testing. Pass 4/5. Notes 5 min.
References: [SAP Help](https://help.sap.com/), [OWASP CBAS](https://owasp.org/projects/core-business-application-security), [CERT-EU ICM advisory](https://cert.europa.eu/publications/security-advisories/2022-011/).

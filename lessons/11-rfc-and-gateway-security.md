# Lesson 11 — RFC and Gateway security
**Duration:** 2 hours | **Lab:** fictional integration diagram.

## Theory (40 min)
RFC connects SAP programs and systems. An RFC destination represents connection configuration; SM59 is a classic administration interface. SMGW is a gateway monitoring interface. The gateway can manage external program activity; secinfo controls starts and reginfo controls registration according to the product configuration. RFC trust, network exposure, service identity and function-level authorization must each be reviewed. SAP Gateway for OData is a different technology.

## Exercise (55 min)
Draw a fictional supplier system, integration host, RFC Gateway and ABAP business service. List approved destinations, owners, intended operations and identity model. Ask for redacted policy evidence and approved program inventory; compare against business requirements. Explain why removing an integration or changing gateway policies without approval can interrupt processing. Record unknowns and a change-managed retest plan. Do not send RFC requests to third-party systems.

## Assessment (20 min)
Distinguish RFC destination, RFC Gateway and OData Gateway; explain secinfo vs reginfo; identify three independent trust boundaries; explain why a reachable service does not establish a finding. Pass 4/5. Notes 5 min.
References: [SAP RFC gateway security files](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7d5f6107f14b48109f4c0624548ccfe1/a2a8c3d8aab14b8e9d21836a1e89af1d.html), [gateway security parameters](https://help.sap.com/docs/ABAP_PLATFORM_NEW/621bb4e3951b4a8ca633ca7ed1c0aba2/48ad5b358bc96744e10000000a421937.html).

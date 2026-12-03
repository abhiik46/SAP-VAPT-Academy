# 02 — ABAP platform and SAP Basis
## Learn
Presentation tier (GUI/browser), application tier (ABAP or Java where applicable), database tier. SID identifies system; instance groups runtime services; client partitions business data logically. DEV/QAS/PRD describe lifecycle roles. Transports move controlled changes.
ABAP dispatcher assigns work to processes: dialog, background, update, spool. Message and enqueue services coordinate communication and locking. ICM handles web communication; RFC gateway supports RFC; native GUI commonly uses DIAG. SAProuter and Web Dispatcher serve different routing/proxy functions. Check actual architecture rather than assuming every service exists.
Basis covers system profiles, monitoring, jobs, transport control, patching, recovery and operations. HA minimizes interruption; DR restores service after disaster; backup supports data recovery.
## Official learning
1. [Introducing SAP ABAP Platform Fundamentals](https://learning.sap.com/courses/introducing-sap-abap-platform-fundamentals) — beginner, no prerequisite; complete all units.
2. [Defining the ABAP Platform Landscape](https://learning.sap.com/courses/introducing-sap-abap-platform-fundamentals/defining-the-abap-platform-landscape).
3. [Technical Implementation and Operation I](https://learning.sap.com/courses/technical-implementation-and-operation-i-of-sap-4hana-and-sap-business-suite) — focus on architecture, operation, users, transports and Fiori infrastructure.
4. [Administrating the ABAP Platform](https://help.sap.com/docs/ABAP_PLATFORM_NEW/b5670aaaa2364a29935f40b16499972d/48b5d6014f18307de10000000a42189b.html?version=202310.002) — choose matching release.
## Practice
Week 3: tiers, SID/client, instances, processes, communication, review. Week 4: profiles, logs, jobs, transports, monitoring, review. Week 5: maintenance, backups, HA/DR, inventory, incident exercise, assessment.
Draw GUI→dispatcher→dialog process→database and browser→ICM→application→database. Create DEV/QAS/PRD inventory (SID, client, instance, release, owner, DB, interfaces). In authorized classic ABAP training, inspect SM51 instances, SM50 work processes, SM37 jobs, ST22 dumps, SM21 log, STMS transports where permitted. Public cloud differs. Offline use fictional entries; diagnose a delayed job versus host outage.
## Check
Explain SID vs client vs instance; RFC vs HTTP; transport vs backup; dialog vs background. Submit architecture diagram and operations inventory.

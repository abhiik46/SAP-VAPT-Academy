# 07 — SAP security administration
Authentication proves identity; authorization determines actions. Classic ABAP authorization objects group fields evaluated by application checks. Roles organize permissions; generated profiles represent authorization data in applicable systems. User types and role design must match business needs. Segregation of duties separates conflicting responsibilities. Public cloud IAM and BTP role collections differ from classic ABAP PFCG roles. Learn secure communication, SSO, audit logging, patch governance and user lifecycle.
## Official learning
1. [Exploring the Fundamentals of SAP System Security](https://learning.sap.com/courses/exploring-the-fundamentals-of-sap-system-security) — intermediate; SAPTEC prerequisite, complete after module 02.
2. [Managing User Access and Security of SAP S/4HANA and Public Cloud](https://learning.sap.com/learning-journeys/managing-user-access-and-security-of-sap-s-4-hana-and-sap-s-4hana-cloud-public-edition).
3. [ABAP Platform Security Guide](https://help.sap.com/docs/ABAP_PLATFORM_NEW/621bb4e3951b4a8ca633ca7ed1c0aba2/4aaf6fd65e233893e10000000a42189c.html?locale=en-US) — identity, authorizations, network and audit.
4. [Application Server ABAP Security](https://help.sap.com/docs/ABAP_PLATFORM_NEW/621bb4e3951b4a8ca633ca7ed1c0aba2/4dde53b3e9142e51e10000000a42189c.html).
## Practice
Week 12: authentication, users, roles, authorization objects, SoD, review. Week 13: SSO/TLS, audit, cloud IAM, patch governance, role review, assessment.
Construct a role matrix for buyer, receiver, invoice clerk, payment approver and administrator. Identify conflicting duties, propose approval and evidence requirements. In authorized classic ABAP training, examine SU01, PFCG, SU53 and SUIM only as permitted; document what each shows. No changes to shared systems. For cloud, use course-specific IAM exercises.
## Check
Explain why a successful login does not imply permission, what SU53 can help diagnose, why least privilege matters, and how to distinguish business role conflicts from technical administration. Submit role matrix and user lifecycle flow.

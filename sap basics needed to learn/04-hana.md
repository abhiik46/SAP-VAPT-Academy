# 04 — SAP HANA database
HANA is an in-memory relational database with persistent storage and recovery mechanisms. Learn row/column storage, SQL, tenants, users and roles, backup, recovery, monitoring and replication. Application authorization is distinct from database privileges. HANA Cloud and self-managed HANA differ in operational responsibilities.
## Official learning
1. [Installing and Administering SAP HANA](https://learning.sap.com/courses/installing-and-administering-sap-hana) — focus on architecture, administration, backup and security.
2. [Database Administration for SAP HANA](https://help.sap.com/docs/ABAP_PLATFORM_NEW/b5670aaaa2364a29935f40b16499972d/6f166c4e61414be792153de21a7385f1.html).
3. [SAP HANA platform documentation](https://help.sap.com/viewer/p/SAP_HANA_PLATFORM) — select release and administration/security guides.
## Practice
Week 8: architecture, SQL, users/roles, monitoring, recovery, review.
Generic SQL exercise in local SQLite (not HANA runtime):
```sql
CREATE TABLE orders (id INTEGER PRIMARY KEY, amount INTEGER, status VARCHAR(20));
INSERT INTO orders VALUES (1,5000,'OPEN');
INSERT INTO orders VALUES (2,3000,'PAID');
SELECT status,SUM(amount) FROM orders GROUP BY status;
```
Expected OPEN 5000 and PAID 3000. In genuine approved HANA training, follow the official SQL/monitoring exercises. Record edition and version. Design recovery targets and verification steps for a fictional outage.
## Check
Explain persistence, row vs column storage, database vs application roles, RPO vs RTO, backup vs replication.

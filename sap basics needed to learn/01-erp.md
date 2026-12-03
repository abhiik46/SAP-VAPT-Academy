# 01 — ERP and business processes
## Learn
ERP connects business functions using shared business data and controlled transactions. ECC is the older ERP generation; S/4HANA is built on HANA and includes redesigned business data models. Understand on-premises, private cloud and public cloud as distinct operating models. Company code is an accounting unit; plant is an operational unit; purchasing organization and sales organization represent purchasing/sales responsibilities. Master data includes materials and business partners; transactions include orders, receipts and invoices.
FI/CO: financial and management accounting. MM: materials and procurement. SD: sales and distribution. PP: production planning. Learn their interfaces, not detailed functional customizing.
## Official learning
1. [Applying End-to-End Business Processes in SAP](https://learning.sap.com/learning-journeys/applying-end-to-end-business-processes-in-sap-business-suite) — study integrated purchasing, sales, manufacturing and accounting.
2. [Identifying End-to-End Business Processes Across Industries](https://learning.sap.com/courses/navigating-integrated-erp-processes-in-the-sap-autonomous-enterprise/identifying-end-to-end-business-processes-across-industries_af3846be-6050-499a-b431-65612ff73c44) — understand process boundaries.
3. [S/4HANA product documentation](https://help.sap.com/docs/r/p/SAP_S4HANA_ON-PREMISE) — select edition and release; locate business process documentation.
## Practice
Week 1: ERP terminology, product generations, organization units, master data, FI/CO, review.
Week 2: procurement, sales, manufacturing, financial close, cross-module dependencies, assessment.
Map requisition → purchase order → goods receipt → invoice → payment. Separately map sales order → delivery → goods issue → billing → payment receipt. For 100 units at INR 50 each, calculate order value (5,000 before tax), identify buyer, warehouse and accountant, and explain why approval and payment duties should be separated. Use official guided exercises if available; otherwise use fictional document IDs.
## Check
Company code is not a server. Goods receipt is not payment. Master data is not an invoice. Explain how a procurement event affects accounting. Pass when both process maps and role responsibilities can be explained without notes.

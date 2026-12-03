# 03 — ABAP and data models
ABAP implements business logic. Learn types, variables, conditions, loops, internal tables, methods, classes, exception handling and ABAP SQL. Dictionary defines data structures; CDS models data and semantics; RAP provides business object behavior and service exposure. ABAP Cloud uses released interfaces and restricted language features; classic programs are not necessarily cloud compatible.
## Official sequence
1. [Learning Basic ABAP Programming](https://learning.sap.com/courses/basic-abap-programming).
2. [Building Data Models with ABAP Dictionary and CDS](https://learning.sap.com/courses/building-data-models-with-the-abap-dictionary-and-abap-core-data-services).
3. [Acquiring Core ABAP Skills](https://learning.sap.com/learning-journeys/acquiring-core-abap-skills) — extend as needed.
4. [Building Transactional Apps with RAP](https://learning.sap.com/courses/building-transactional-apps-with-the-abap-restful-application-programming-model) — introductory concepts first.
## Practice
Week 6: syntax, conditions, loops, internal tables, ABAP SQL, review. Week 7: objects, exceptions, dictionary, CDS, RAP, assessment.
Classic ABAP illustration (not ABAP Cloud):
```abap
REPORT z_study_total.
DATA total TYPE i.
DO 5 TIMES.
  total = total + sy-index.
ENDDO.
WRITE total.
```
Expected: 15. Explain each statement. Model an order with ID, quantity and status. Write a validation requiring positive quantity. In approved ADT training, use official exercises and your own objects. Offline write pseudocode and mark unexecuted.
## Check
Distinguish internal tables from database tables, CDS from RAP, and classic ABAP from ABAP Cloud. Explain why input validation and business authorization are separate concerns.

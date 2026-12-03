
# Requirements Traceability Matrix

Status: Draft — test execution evidence to be added.

| Requirement | Test level | Testing technique | Proposed verification |
|---|---|---|---|
| FR-01 Student Management | Unit | Equivalence partitioning, negative testing | Valid, duplicate, blank and invalid student inputs |
| FR-02 Assessment Management | Unit | Boundary value analysis | Weight values at 0, 1 and outside the valid range |
| FR-03 Grade Validation | Unit | Boundary value analysis | Scores -0.01, 0, 100 and 100.01 |
| FR-04 Weighted Calculation | Unit | Example-based and exception testing | Weighted totals, incomplete weight sums and missing-grade modes |
| FR-05 Grade Classification | Unit | Boundary value analysis | Grade boundaries 40, 50, 60 and 70 |
| FR-06 CSV Import/Export | Integration | Round-trip and malformed-input testing | Valid files, missing cells, duplicate records |
| FR-07 JSON Persistence | Integration | Round-trip and negative testing | Save/reload consistency and malformed JSON |
| FR-08 CLI Operation | System | End-to-end and error-path testing | Valid CSV execution, missing input file |
| FR-09 Class Average | Unit | Example-based and exception testing | Multiple students, one student, empty class |
| QR-01 Numerical Accuracy | Unit | Independent numerical oracle | Compare calculations against Decimal reference values |
| QR-02 Robustness | Unit/Integration | Negative and fault-injection testing | Consistent domain-specific errors |
| QR-03 Test Coverage | Across levels | Statement and branch coverage | Measure pytest-cov results and inspect uncovered branches |
| QR-04 Performance | System | Benchmark testing | Measure runtime across several dataset sizes |
| QR-05 Automation | CI | Automated regression testing | Verify pipeline runs after changes |
| QL-01 Maintainability | Static review | Code inspection | Check modularity, naming and responsibilities |
| QL-02 Diagnostic Quality | Integration | Logging inspection | Verify meaningful and safe diagnostic output |
| QL-03 Data Privacy | Integration/Review | Log inspection | Check that logs do not expose unnecessary student data |


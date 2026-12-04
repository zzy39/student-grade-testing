
## Implemented Test Traceability

Status: Based on the 46-test local pytest suite.
The mappings below identify relevant tests but do not
establish full acceptance-criteria coverage.

| Requirement | Implemented Test | Technique | Evidence Status |
|---|---|---|---|
| FR-01 Student Management | test_duplicate_student_id, test_student_lifecycle, test_rename_student_rejects_nonstring_name | Unit, negative, regression | Partial |
| FR-02 Assessment Management | test_invalid_weight_partition, test_exact_weight_sum, test_weights_cannot_exceed_one | Boundary, equivalence | Partial |
| FR-03 Grade Validation | test_invalid_scores_rejected, test_score_boundary_partition | Boundary, equivalence | Supported |
| FR-04 Weighted Calculation | test_weighted_total, test_missing_grades_modes, test_weight_sum_below_one_refused | Unit, negative | Supported |
| FR-05 Letter Grade Classification | test_letter_grade_cutoffs | Boundary value | Supported |
| FR-06 CSV Import/Export | test_csv_round_trip, test_csv_reject_header, test_truncated_csv_row_rejected_with_domain_error | Integration, negative | Partial |
| FR-07 JSON Persistence | test_json_round_trip, test_json_invalid_score_rejected | Integration, negative | Partial |
| FR-08 CLI Operation | test_cli_valid_csv, test_cli_missing_csv | System, error-path | Partial |
| FR-09 Class Average | test_average_two_students, test_no_students_average_raises | Unit, negative | Partial |
| QR-01 Numerical Accuracy | test_weighted_total, test_exact_weight_sum | Decimal arithmetic | Partial |
| QR-02 Robustness | test_nonstring_student_name_graceful_rejection, test_rename_student_rejects_nonstring_name | Negative, regression | Partial |
| QR-03 Test Coverage | pytest-cov statement and branch report | Structural coverage | Measured: 95% |
| QR-04 Performance | No benchmark yet | Performance testing | Not tested |
| QR-05 Automation | GitHub Actions workflow | Continuous integration | Previously verified |
| QL-01 Maintainability | No formal review record yet | Static review | Not assessed |
| QL-02 Diagnostic Quality | test_missing_csv_fields_produce_warning | Instrumentation | Partial |
| QL-03 Data Privacy | test_warning_does_not_expose_student_information | Log inspection | Partial |

## Traceability Evaluation

The test suite includes examples of unit, integration,
system, boundary, negative and regression testing.

The matrix identifies relevant automated tests for
most functional requirements.

However, several requirements have only partial evidence:
- FR-01: not all invalid rename types have been tested.
- FR-06: malformed multiline CSV files remain untested.
- FR-08: additional CLI error paths are not covered.
- QR-04: no performance measurements have been collected.
- QL-01: a formal code review has not yet been recorded.

A test being mapped to a requirement does not necessarily
prove that every acceptance criterion is satisfied.

Further tests and review evidence will be added during
LO3, LO4 and LO5.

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



# LO3 — Test Results and Adequacy Evaluation

Project: Student Grade Management System
Branch: testing-review-2026
Status: Locally verified

## 1. Test Execution Summary

Environment:
- Operating system: macOS
- Python: 3.12.4
- pytest: 9.2.0
- pytest-cov: 7.1.0

Results:
- Tests collected: 46
- Passed: 46
- Failed: 0
- Execution time: 0.07 seconds
- Overall combined coverage: 95%

## 2. Coverage Results

| Module | Statements | Missing | Branches | Partial | Combined Coverage |
|---|---:|---:|---:|---:|---:|
| gradebook/__init__.py | 2 | 0 | 0 | 0 | 100% |
| gradebook/cli.py | 19 | 1 | 4 | 1 | 91% |
| gradebook/core.py | 104 | 5 | 46 | 5 | 93% |
| gradebook/storage.py | 45 | 0 | 20 | 0 | 100% |
| TOTAL | 170 | 6 | 70 | 6 | 95% |

## 3. Testing Techniques Applied

- Boundary value analysis: score and grade thresholds.
- Equivalence partitioning: valid and invalid score and weight inputs.
- Unit testing: student management and grade calculations.
- Integration testing: CSV and JSON round-trip operations.
- System testing: command-line input processing.
- Regression testing: defect correction and repeated full-suite execution.
- Instrumentation testing: diagnostic warnings and selected data privacy checks.

## 4. Defect Detection and Correction

D-01:
Non-string student creation initially raised AttributeError.
A type check was added and regression testing confirmed GradebookError.

D-02:
Malformed CSV input initially caused an unexpected TypeError.
Row validation was introduced and regression testing passed.

D-03:
Renaming a student with a non-string name initially raised AttributeError.
A type check was added and the dedicated regression test passed.

D-03 was discovered during the current testing-review-2026 cycle.
D-01 and D-02 were resolved during the earlier testing cycle.

## 5. Test Adequacy Evaluation

Strengths:
- All 46 collected tests passed.
- Combined coverage reached 95%.
- Storage module achieved 100% combined coverage.
- Boundary tests exercise important grade thresholds.
- Negative tests detect several categories of invalid input.

Limitations:
- High coverage does not prove that every requirement is satisfied.
- Some branches remain untested in cli.py and core.py.
- Assertions have not been systematically evaluated using mutation testing.
- Performance and stress testing have not yet been completed.
- Not all invalid input types have been examined.

## 6. Conclusions

The results provide evidence of functional correctness for
the tested requirements and demonstrate successful regression
testing following three documented defect corrections.

However, additional tests and evaluation techniques are needed
to increase confidence in untested paths and non-functional
requirements.


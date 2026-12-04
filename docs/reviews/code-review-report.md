
# LO5 — Code Review Report

Project: Student Grade Management System
Branch: testing-review-2026
Review type: Criteria-based self-inspection

## 1. Review Scope

The following modules were inspected:

- gradebook/core.py
- gradebook/storage.py
- gradebook/cli.py

The inspection used the CR-01 to CR-08 criteria
defined in code-review-checklist.md.

## 2. Review Findings

| ID | Module | Criterion | Finding | Severity | Status |
|---|---|---|---|---|---|
| RF-01 / D-04 | core.py | CR-01, CR-02 | Non-string assessment names caused AttributeError | Medium | Fixed |
| RF-02 | cli.py | CR-06 | Assessment weights are hard-coded | Low | Improvement proposed |
| RF-03 | cli.py | CR-05 | Student information is printed to terminal | Context-dependent | Risk recorded |
| RF-04 / D-05 | storage.py | CR-02, CR-04 | Missing JSON fields caused KeyError | Medium | Fixed |
| RF-05 | storage.py | CR-07 | CSV diagnostic line numbers may be inaccurate for multiline records | Low | Limitation recorded |

## 3. D-04: Assessment Name Validation

The add_assessment() function called name.strip()
without first validating its type.

Three parameterised tests using None, 123 and True
initially failed with AttributeError.

A string-type check was added before the call to strip().

After correction, all three tests passed.

## 4. D-05: JSON Structure Validation

The load_json() function accessed required JSON
fields without checking the top-level structure.

A negative test using JSON containing an assessments
list but no students list initially raised KeyError.

The implementation was changed to validate that the
top-level object contains assessments and students
lists before constructing the gradebook.

After correction, the dedicated test passed.

## 5. Regression Verification

Environment:
- macOS
- Python 3.12.4
- pytest 9.2.0
- pytest-cov 7.1.0

Latest local results:
- Tests collected: 55
- Tests passed: 55
- Tests failed: 0
- Overall combined coverage: 99%
- core.py coverage: 100%
- storage.py coverage: 100%
- cli.py coverage: 91%

The latest previously verified GitHub Actions run
contained 54 passing tests with 99% coverage.

The new D-05 regression test has not yet been
verified in a hosted CI run.

## 6. Evaluation

Strengths:
- The review followed explicit inspection criteria.
- Static findings were checked using dynamic tests.
- D-04 and D-05 were corrected and regression-tested.
- The review examined input validation, persistence,
  data privacy and error handling.

Limitations:
- The review was conducted by the developer rather
  than an independent reviewer.
- Some risks were identified but not dynamically tested.
- JSON validation currently checks the top-level
  structure rather than every nested field.
- Full statement and branch coverage does not guarantee
  complete behavioural correctness.

## 7. Recommendations

1. Extend JSON validation to nested objects.
2. Improve configuration of assessment weights.
3. Consider privacy controls for student data output.
4. Improve CSV line-number reporting for multiline data.
5. Request independent peer review where possible.

## 8. Conclusion

The code review identified two input-validation
defects that were confirmed through failing tests,
corrected and verified using regression testing.

The review also documented remaining design and
diagnostic limitations for future improvement.


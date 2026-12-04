
# LO5 — Code Review Checklist

Project: Student Grade Management System
Branch: testing-review-2026
Status: Review criteria established; inspection pending

## 1. Review Scope

Files selected:
- gradebook/core.py
- gradebook/storage.py
- gradebook/cli.py

## 2. Review Criteria

| ID | Review Criterion | Inspection Question |
|---|---|---|
| CR-01 | Input Validation | Are invalid input types and values rejected? |
| CR-02 | Exception Consistency | Are domain errors reported using GradebookError? |
| CR-03 | Numerical Accuracy | Are Decimal calculations used appropriately? |
| CR-04 | Data Integrity | Are malformed CSV/JSON records handled safely? |
| CR-05 | Privacy | Do diagnostic logs avoid unnecessary student data? |
| CR-06 | Maintainability | Are functions and responsibilities clearly separated? |
| CR-07 | Error Handling | Are CLI failures communicated appropriately? |
| CR-08 | Testability | Can important behaviours be verified independently? |

## 3. Previously Observed Defects

D-01: Non-string student name on creation.
Resolved during the earlier testing cycle.

D-02: Malformed CSV row handling.
Resolved during the earlier testing cycle.

D-03: Non-string name on rename.
Discovered and corrected in the current review cycle.

These defects are historical evidence and do not
constitute a newly completed systematic inspection.

## 4. Inspection Procedure

For each selected function:

1. Read the implementation.
2. Compare behaviour against documented requirements.
3. Apply the relevant review criteria.
4. Record any findings with file and line references.
5. Classify each finding by severity.
6. Propose and verify corrective actions.
7. Record unresolved risks.


## 5. Review Findings

| ID | Location | Criterion | Finding | Severity | Status |
|---|---|---|---|---|---|
| RF-01 | core.py:80 (before fix) | CR-01, CR-02 | Assessment name lacked type validation | Medium | Fixed and verified |

### RF-01 — Assessment Name Validation

During code inspection, add_assessment() was found to call
name.strip() without checking the input type.

Three parameterised tests were executed using:
- None
- 123
- True

All three initially failed with AttributeError rather
than the expected GradebookError.

After adding input type validation:
- All three regression tests passed.
- Full regression suite: 54 passed, 0 failed.
- Overall code coverage: 99%.
- core.py coverage: 100%.

### Residual Risks

The review of storage.py and cli.py is still pending.
High code coverage does not guarantee defect-free software.

## 6. Review Limitations

A self-review is not equivalent to an independent
peer inspection.

Static inspection cannot demonstrate runtime
correctness and must be complemented by testing.


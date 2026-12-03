
# Defect Report D-03

## 1. Defect Identification

ID: D-03
Title: Non-string student name causes unexpected exception
Component: gradebook/core.py
Function: Gradebook.rename_student()
Severity: Medium (provisional)
Status: Fixed and locally verified

Related requirements:
- FR-01: Student Management
- QR-02: Robustness

## 2. Test Case

Test ID: test_rename_student_rejects_nonstring_name

File: tests/test_robustness_review.py

Test input:
- Student ID: "S001"
- Original name: "Alice"
- New name: None

Expected result:
GradebookError should be raised for an invalid name type.

Actual result before fix:
AttributeError: 'NoneType' object has no attribute 'strip'

## 3. Root Cause

The rename_student() function called name.strip()
without checking whether name was a string.

This resulted in an unexpected Python AttributeError
instead of the application's domain-specific
GradebookError.

## 4. Corrective Action

An isinstance(name, str) check was added before
calling strip().

Invalid name types now raise GradebookError.
Existing whitespace validation remains unchanged.

## 5. Regression Testing

The dedicated test was rerun after the fix and passed.

The full pytest regression suite was also executed:

- Tests collected: 46
- Passed: 46
- Failed: 0
- Overall code coverage: 95%
- gradebook/core.py coverage: 93%

Environment:
- macOS
- Python 3.12.4
- pytest 9.2.0

## 6. Evaluation

The fix improves consistency between student creation
and renaming operations.

The test demonstrates that invalid input types are
handled using the expected domain exception.

However, a single test using None does not exhaustively
verify all invalid input types.

Future tests should consider integers, lists, booleans
and custom objects.

## 7. Evidence

- Before-fix pytest failure: AttributeError in core.py
- After-fix pytest result: 46 passed
- Modified source: gradebook/core.py
- Regression test: tests/test_robustness_review.py

Evidence can be traced through the testing-review-2026
Git branch and associated commits.


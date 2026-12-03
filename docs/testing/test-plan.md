
# LO2 — Software Test Plan

Project: Student Grade Management System
Version: 1.0
Status: Draft
Testing branch: testing-review-2026

## 1. Testing Objectives

The aim of this test plan is to evaluate the functional
correctness, numerical accuracy, robustness and reliability
of the Student Grade Management System.

Testing will be based on the requirements identified in LO1.

## 2. Scope of Testing

### In Scope

- Student management and input validation
- Assessment weight validation
- Weighted grade calculations
- Letter grade boundaries
- Class average calculations
- CSV import and export
- JSON persistence
- Command-line interface
- Exception handling and diagnostic information

### Out of Scope

- User authentication
- Database security
- Graphical user interface testing
- Network and distributed-system testing

These features are outside the current application's scope.

## 3. Test Levels and Techniques

| Level | Technique | Target |
|---|---|---|
| Unit | Boundary value analysis | Grade and weight limits |
| Unit | Equivalence partitioning | Valid and invalid inputs |
| Unit | White-box testing | Calculation and validation branches |
| Integration | Round-trip testing | CSV and JSON persistence |
| Integration | Fault injection | Malformed input records |
| System | End-to-end testing | CLI processing |
| Regression | Automated pytest | Previously verified behaviour |

## 4. Testing Priorities

High Priority:
- Incorrect weighted results
- Invalid grades and weights
- Malformed CSV input
- Inconsistent exception handling

Medium Priority:
- JSON persistence
- Letter grade classification
- CLI error reporting

Lower Priority:
- Large dataset performance
- Maintainability improvements

## 5. Test Environment

Language: Python
Framework: pytest
Coverage tool: pytest-cov
Local environment: macOS
CI environment: GitHub Actions (Linux)
Version control: Git

Exact tool versions will be recorded during execution.

## 6. Entry Criteria

Testing may begin when:

- Requirements have been documented.
- The existing application can be executed.
- The testing environment is available.
- Expected results have been defined for the selected tests.

## 7. Exit Criteria

The proposed exit criteria are:

- All critical functional requirements have passing tests.
- All known high-priority defects are resolved or documented.
- At least 95% overall code coverage is achieved.
- The automated regression suite passes.
- Remaining testing limitations are recorded.

Coverage alone will not be treated as sufficient evidence
of software correctness.

## 8. Test Evidence

Evidence will include:

- Test case specifications
- pytest execution logs
- Statement and branch coverage reports
- Defect reports
- Code review findings
- CI workflow execution records

All results will be linked to the corresponding requirements.

## 9. Testing Lifecycle

The existing application has already undergone an earlier
testing cycle. This new review will use an iterative,
risk-based approach.

New tests will be designed from documented requirements.
Where defects are discovered, failing tests will be retained
to demonstrate the problem before the implementation is fixed.

Regression tests and coverage analysis will be repeated
after each significant change.


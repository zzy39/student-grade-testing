
# Test Strategy — Student Grade Management System

Version: 1.0
Status: Draft
Related documents: requirements.md, traceability.md

## 1. Testing Objectives

The objective is to assess the correctness, robustness and reliability of the Student Grade Management System.

Testing will focus on grade calculations, input validation, data persistence, command-line operations and error handling.

## 2. Selected Testing Approaches

### 2.1 Unit Testing

Unit testing will be used for isolated functions in core.py, including student management, assessment weights, grade validation and weighted calculations.

This approach is appropriate because these functions have clearly defined inputs, outputs and exceptions.

Limitation: Unit testing alone cannot demonstrate that the complete application operates correctly.

### 2.2 Boundary Value Analysis

Boundary value analysis will be applied to numerical requirements, including grade limits (0 and 100), assessment weights and letter-grade thresholds (40, 50, 60 and 70).

These boundaries are important because incorrect comparison operators may cause invalid values to be accepted or valid values to be rejected.

Limitation: Boundary tests do not cover every possible numerical input.

### 2.3 Equivalence Partitioning

Inputs will be divided into valid and invalid classes.

For example, student names will be tested using valid strings, empty strings, whitespace-only strings and non-string values.

This reduces the number of tests needed while still examining different categories of input.

Limitation: Values within the same partition may not always behave identically.

### 2.4 Integration Testing

Integration tests will verify interactions between gradebook logic and CSV/JSON storage.

Round-trip tests will check whether data remains consistent after export and re-import.

Limitation: Round-trip tests may miss defects that affect both export and import in the same way.

### 2.5 System Testing

The command-line interface will be tested using valid input files and invalid or missing files.

This checks the end-to-end workflow from data input to result generation.

Limitation: The current tests do not establish cross-platform compatibility across all supported environments.

### 2.6 White-box Testing and Coverage

pytest-cov will measure statement and branch coverage to identify untested code paths.

Coverage results will guide additional test design.

Limitation: High coverage does not guarantee that assertions are correct or that all requirements have been tested.

### 2.7 Regression Testing

Regression tests will be executed after defect fixes or code changes.

The aim is to confirm that corrected behaviour is preserved and previously working functions remain unaffected.

Limitation: Regression tests can only detect faults represented by the existing test suite.

## 3. Risk-based Prioritisation

High priority:
- Incorrect weighted grade calculations.
- Invalid grade or assessment inputs.
- Corrupted or incomplete imported records.

Medium priority:
- Data persistence consistency.
- CLI error handling.
- Letter-grade boundaries.

Lower priority:
- Performance on unusually large datasets.
- Maintainability improvements.

Priorities are based on the likely impact of incorrect academic results and the complexity of the affected components.

## 4. Evaluation Criteria

The testing process will be evaluated using:

- Requirement coverage and traceability.
- Number of passed, failed and skipped tests.
- Statement and branch coverage.
- Defects identified and verified through regression tests.
- Robustness against malformed input.
- Performance measurements where relevant.

The initial target is at least 95% combined code coverage, but requirement satisfaction and test quality will also be evaluated.

## 5. Limitations and Planned Improvements

The strategy does not provide exhaustive input testing.

Further work may include property-based testing, mutation testing, performance benchmarks and additional code review.

These techniques will only be reported as completed after they have been implemented and their results recorded.



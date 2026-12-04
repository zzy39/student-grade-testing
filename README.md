Student Grade Management System

Software Testing Portfolio — Final Submission 2026/27

Course: Software Testing (INFR10057)
University: University of Edinburgh
Final Branch: testing-review-2026

1. Project Overview

This repository contains a Python-based Student Grade Management System and the supporting evidence for the Software Testing coursework.

The application manages student records, assessment weights and grades. Its main functions include:

Student registration, updating and removal

Assessment configuration and score validation

Weighted grade and class average calculations

Letter grade classification

CSV import and export

JSON data persistence

The implementation is organised into three modules:

Module

Responsibility

gradebook/core.py

Grade calculations, student records and input validation

gradebook/storage.py

CSV and JSON data processing

gradebook/cli.py

Command-line interface

2. Final Testing Results

The final automated test suite was executed locally and through GitHub Actions.

Metric

Verified Result

Automated tests

55

Passed

55

Failed

0

Overall combined coverage

99%

Core module coverage

100%

Storage module coverage

100%

CLI module coverage

91%

CI platform

GitHub Actions

CI execution

Successful

Verified CI Run:
https://github.com/zzy39/student-grade-testing/actions/runs/47250162782

Coverage was measured using pytest-cov with branch coverage enabled. High coverage provides useful evidence of test execution but does not guarantee the absence of defects.

3. Supporting Evidence for Learning Outcomes

LO1 — Requirements Analysis and Testing Strategy

Requirements, testing strategies and traceability:

docs/requirements/requirements.md

docs/requirements/traceability.md

docs/requirements/test-strategy.md

LO2 — Test Planning and Instrumentation

Test planning, risk assessment and instrumentation:

docs/testing/test-plan.md

docs/testing/risk-register.md

docs/testing/instrumentation-evaluation.md

LO3 — Testing Techniques and Results

Automated test implementation, execution results and adequacy evaluation:

tests/

docs/testing/test-results-summary.md

docs/testing/coverage-gap-analysis.md

LO4 — Evaluation of Testing Limitations

Coverage analysis, benchmarking and performance evaluation:

benchmarks/benchmark_gradebook.py

benchmarks/results.csv

docs/testing/performance-evaluation.md

docs/testing/coverage-gap-analysis.md

LO5 — Code Review and Automated Testing

Code inspection, defect correction and continuous integration:

docs/reviews/code-review-checklist.md

docs/reviews/code-review-report.md

docs/reviews/ci-evaluation.md

.github/workflows/tests.yml

.gitlab-ci.yml

The code review identified and corrected input-validation defects, including:

D-04: Invalid assessment name types produced an unexpected AttributeError.

D-05: Missing JSON fields produced an unexpected KeyError.

Both defects were reproduced through negative tests and verified after correction.

GitHub Actions successfully executed the final 55-test suite. A GitLab CI configuration is included, but successful execution on the university GitLab instance has not been verified.

4. Running the Tests

Install the development dependencies:

python -m pip install -r requirements-dev.txt

Execute the automated tests with statement and branch coverage:

python -m pytest --cov=gradebook --cov-branch --cov-report=term-missing

Run the performance benchmark:

PYTHONPATH=. python benchmarks/benchmark_gradebook.py

5. Evaluation and Limitations

The testing process combines unit, integration, boundary-value, equivalence-partitioning, negative and regression testing.

Remaining limitations include:

Limited testing across Python versions and operating systems

Incomplete independent review of the implementation

Potential privacy considerations when displaying student information

Opportunities for stronger nested JSON validation

Limited performance workload diversity

Further improvements could include property-based testing, mutation testing, expanded CI configurations and independent code review.

6. Final Submission

The authoritative coursework branch is testing-review-2026.

This branch contains the final implementation, automated tests, supporting documents, code review findings and performance evidence.

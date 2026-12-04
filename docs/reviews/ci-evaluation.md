
# LO5 — Continuous Integration Evaluation

Project: Student Grade Management System
Branch: testing-review-2026
Status: Verified using GitHub Actions

## 1. CI Implementation

The project uses GitHub Actions to automate Python
testing and coverage measurement.

The workflow is defined in:

.github/workflows/tests.yml

A separate GitLab CI configuration was also created
in .gitlab-ci.yml, but its execution has not been verified.

## 2. Automated Testing Process

The GitHub Actions workflow:

1. Checks out the repository.
2. Configures the Python environment.
3. Installs the project and testing dependencies.
4. Runs pytest with branch coverage measurement.
5. Generates and uploads a coverage artifact.

This allows automated regression testing following
repository changes.

## 3. Verified CI Execution

Platform: GitHub Actions
Workflow: Python automated tests
Branch: testing-review-2026
Commit: e9f926f
Run ID: 47247475518

Results:
- Tests collected: 54
- Tests passed: 54
- Tests failed: 0
- Overall combined coverage: 99%
- Test execution time: 0.17 seconds

CI evidence:
https://github.com/zzy39/student-grade-testing/actions/runs/47247475518

The successful run demonstrates that the automated
test suite can execute in a hosted CI environment.

## 4. Effectiveness

The CI process improves testing repeatability by
executing the same automated test suite in a
standardised environment.

It can identify regression failures following changes
pushed to the repository.

Coverage reporting provides additional information
about exercised statements and branches.

The workflow also generates an artifact that can be
used for subsequent review.

## 5. Limitations

- The workflow currently demonstrates testing on
  a single CI configuration.
- Successful tests do not prove the absence of defects.
- Coverage does not measure assertion effectiveness.
- Performance benchmarking is not integrated into CI.
- GitLab CI execution has not been demonstrated.
- The workflow reports a Node.js 20 deprecation warning.

## 6. Proposed Improvements

- Add a Python version matrix.
- Introduce mutation testing to evaluate test quality.
- Add automated linting or static analysis.
- Consider a minimum coverage threshold.
- Integrate selected performance regression checks.
- Update GitHub Actions dependencies to address
  compatibility warnings.

## 7. Conclusion

The GitHub Actions workflow successfully executed
54 automated tests with 99% combined coverage.

This provides practical evidence of an automated
regression testing process and supports repeatable
software quality assessment.

However, further improvements would be required
for broader compatibility and stronger test adequacy.


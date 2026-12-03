
# LO2 — Testing Risk Register

Project: Student Grade Management System
Version: 1.0
Status: Initial risk assessment

## 1. Risk Assessment Method

Each risk is assessed using:

- Likelihood (L): 1 = Low, 2 = Medium, 3 = High
- Impact (I): 1 = Low, 2 = Medium, 3 = High
- Risk Score = Likelihood × Impact

These are qualitative planning estimates, not measured
probabilities.

## 2. Risk Register

| ID | Risk | L | I | Score | Planned Test |
|---|---|---:|---:|---:|---|
| R01 | Incorrect weighted grade calculation | 2 | 3 | 6 | Independent expected-value tests |
| R02 | Invalid scores accepted | 2 | 3 | 6 | Boundary value analysis |
| R03 | Invalid assessment weights | 2 | 3 | 6 | Weight boundary tests |
| R04 | Malformed CSV causes unexpected errors | 2 | 3 | 6 | Negative integration tests |
| R05 | Non-string rename input causes an unexpected exception | 2 | 2 | 4 | Invalid-type unit test |
| R06 | Export/import changes stored values | 2 | 3 | 6 | CSV and JSON round-trip tests |
| R07 | CLI fails to handle missing files | 2 | 2 | 4 | CLI error-path tests |
| R08 | Performance deteriorates with larger datasets | 2 | 2 | 4 | Dataset-size benchmark |
| R09 | Diagnostic output exposes student information | 1 | 3 | 3 | Logging privacy inspection |
| R10 | Code changes introduce regressions | 2 | 3 | 6 | Automated regression suite |

## 3. Test Prioritisation

High priority: Score 6–9
Medium priority: Score 3–4
Low priority: Score 1–2

High-priority risks will be examined first because
they could compromise the correctness or integrity
of academic results.

## 4. Evaluation of the Current Test Plan

### Strengths

- Tests are linked to identified software requirements.
- High-risk numerical and data-validation operations
  receive priority.
- Unit, integration and system testing are included.
- Automated regression testing supports repeatability.
- The planned coverage analysis can reveal untested branches.

### Limitations

- The likelihood and impact scores are subjective estimates.
- The current plan does not establish statistically
  representative input distributions.
- Performance thresholds require measurement and
  justification before acceptance.
- Existing test coverage may hide weak assertions.
- Some robustness problems may remain outside the
  selected input partitions.

## 5. Planned Improvements

- Add targeted tests for uncovered branches.
- Test non-string student names during rename operations.
- Measure performance with increasing dataset sizes.
- Consider mutation testing to evaluate assertion quality.
- Review whether the test plan adequately addresses
  identified requirements.

## 6. Review Status

This document is an initial evaluation of the test plan.

Risk scores and priorities will be revisited after
test execution, defect discovery and coverage analysis.


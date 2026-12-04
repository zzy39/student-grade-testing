
# LO4 — Coverage Gap Analysis

Project: Student Grade Management System
Branch: testing-review-2026
Status: Locally verified

## 1. Objective

This analysis evaluates the effectiveness of targeted
testing in addressing previously uncovered code paths.

Coverage was used to identify testing gaps, not as a
standalone measure of software correctness.

## 2. Coverage Evolution

| Stage | Passed Tests | Overall Coverage |
|---|---:|---:|
| Instrumentation validation | 45 | 95% |
| D-03 regression verification | 46 | 95% |
| Additional exception-path tests | 48 | 97% |
| Remaining input boundaries | 51 | 99% |

## 3. Improvements

Targeted tests were added for:

- Duplicate assessment names.
- Invalid missing-grade processing modes.
- Blank assessment names.
- Blank student identifiers.
- Blank student names during rename operations.

All five tests passed.

This improved coverage of input-validation branches
in gradebook/core.py from 93% to 100%.

## 4. Remaining Coverage Gap

The only uncovered statement in the latest report is:

gradebook/cli.py, line 24

This statement calls main() when cli.py is executed
directly as the program entry point.

The existing tests verify CLI behaviour but do not
exercise this exact entry-point statement within the
coverage measurement process.

## 5. Adequacy Evaluation

Strengths:
- All 51 tests pass.
- Overall combined coverage is 99%.
- Core and storage modules achieve 100% coverage.
- Targeted tests address previously identified gaps.
- The testing process demonstrates iterative improvement.

Limitations:
- Coverage measures execution, not assertion quality.
- Some invalid input combinations may remain untested.
- Performance evidence is limited to one local system.
- The remaining CLI entry point is not covered.
- Mutation testing has not yet been performed.

## 6. Improvement Priorities

High priority:
- Maintain regression tests for previously fixed defects.
- Evaluate assertion effectiveness using mutation testing.

Medium priority:
- Add an end-to-end subprocess CLI entry-point test.
- Extend invalid input-type testing.

Lower priority:
- Increase coverage solely to execute the remaining
  entry-point line without additional behavioural value.

## 7. Conclusion

The targeted tests increased overall coverage from
95% to 99% while maintaining a fully passing test suite.

The remaining uncovered line is associated with
direct CLI execution.

Further improvement should prioritise test effectiveness,
requirement coverage and robustness rather than
coverage percentage alone.


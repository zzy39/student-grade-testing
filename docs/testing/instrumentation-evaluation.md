
# LO2 — Instrumentation Evaluation

Project: Student Grade Management System
Status: Verified locally

## 1. Instrumentation Design

The CSV import function was instrumented using Python's
logging module.

The logger records the line number and reason when a CSV
record contains missing required fields or unexpected
extra columns.

The implementation uses logging.WARNING for rejected
records and preserves the existing GradebookError behaviour.

## 2. Implementation

Instrumentation was introduced in gradebook/storage.py.

The import function uses:

- enumerate(reader, start=2) to identify CSV row numbers.
- logger.warning() to record rejected records.
- GradebookError to report input validation failures.

The diagnostic message contains an error category and
row number rather than student names or assessment scores.

## 3. Validation Results

Test environment:
- macOS
- Python 3.12.4
- pytest 9.2.0
- pytest-cov 7.1.0

New instrumentation tests:

1. test_missing_csv_fields_produce_warning — PASSED
2. test_warning_does_not_expose_student_information — PASSED

Full regression suite:
- 45 tests passed
- 0 tests failed
- Overall code coverage: 95%
- storage.py coverage: 100%

## 4. Effectiveness

The instrumentation improves diagnostic information
by identifying the line where malformed CSV data is
rejected.

Automated tests verify that warning messages are generated
and do not directly disclose selected student identifiers,
names or assessment values.

The existing regression tests continue to pass, suggesting
that the instrumentation has not disrupted previously
tested behaviour.

## 5. Limitations

- Logging currently focuses on malformed CSV rows.
- Header errors and other validation failures do not yet
  have equally detailed diagnostic information.
- Tests inspect selected examples, not every possible input.
- CSV line numbering may be inaccurate for records
  containing embedded newlines.
- Logging privacy has not been formally audited.
- High code coverage does not establish complete correctness.

## 6. Proposed Improvements

- Add consistent diagnostics for header validation failures.
- Consider using reader.line_num for physical line reporting.
- Test malformed CSV files containing quoted multiline fields.
- Add structured error categories without recording personal data.
- Review logs for accidental disclosure across all error paths.

## 7. Conclusion

The instrumentation provides useful evidence for locating
malformed CSV records while limiting unnecessary data
exposure.

However, further testing and instrumentation would be
needed to establish comprehensive diagnostic coverage.


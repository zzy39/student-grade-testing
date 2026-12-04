
# LO4 — Performance and Testing Evaluation

Project: Student Grade Management System
Branch: testing-review-2026
Status: Initial performance baseline

## 1. Benchmark Objective

The objective was to investigate how in-memory gradebook
processing time changes with the number of students.

The benchmark creates student records, records assessment
scores and calculates weighted totals.

It does not measure CSV import/export or disk I/O.

## 2. Method

Three dataset sizes were examined:
100, 1,000 and 10,000 students.

Each benchmark invocation measured each size five times
and reported the median execution time.

Three independent benchmark invocations were performed.

The results are exploratory measurements rather than
a statistically representative performance study.

## 3. Results

| Students | Run 1 (ms) | Run 2 (ms) | Run 3 (ms) |
|---|---:|---:|---:|
| 100 | 0.223 | 0.244 | 0.213 |
| 1,000 | 2.201 | 2.184 | 2.155 |
| 10,000 | 23.146 | 22.960 | 22.823 |

The final run is saved in benchmarks/results.csv.

## 4. Evaluation

The observed processing time increased approximately
in proportion to the number of student records.

The results are consistent with near-linear scaling
over the measured range.

However, the benchmark results alone cannot establish
the algorithm's asymptotic time complexity.

## 5. Limitations

- Only one local machine was used.
- The benchmark does not include CSV or JSON I/O.
- CPU load and background activity were not controlled.
- Memory consumption was not measured.
- Only three dataset sizes were assessed.
- The timer includes record creation, grade recording
  and weighted-total calculation.
- Very short timings may be affected by measurement noise.

## 6. Proposed Performance Targets

Based on the exploratory baseline, the following
provisional targets are proposed for a future benchmark
under the same hardware and software conditions:

- 1,000 students: median time below 5 ms.
- 10,000 students: median time below 50 ms.

These are proposed follow-up targets, not thresholds
established before the initial measurements.

A subsequent independent measurement will be required
to assess whether these targets are consistently achieved.

## 7. Planned Improvements

- Repeat measurements in a controlled environment.
- Introduce larger datasets.
- Measure memory consumption.
- Benchmark CSV import/export separately.
- Compare results across multiple Python versions.
- Report variation and uncertainty across repeated runs.

## 8. Conclusion

The initial benchmark provides evidence of reasonable
in-memory processing performance for the tested data
sizes.

However, further controlled measurements are needed
to establish reliable performance guarantees.


# Independent testing challenges

These are prompts to investigate, not claims that bugs exist.

1. Exact boundaries: 0, 100, -0.01, 100.01, and malformed numbers.
2. Assessments whose weights add to exactly 1 versus 0.999 or 1.001.
3. Empty classes, empty assessment sets, unknown IDs, and duplicate names.
4. Blank/whitespace student names or assessment names.
5. CSV headers in a different column order; malformed rows; duplicate IDs.
6. CSV formula-like cell values and potentially dangerous spreadsheet rendering.
7. JSON with unknown keys, malformed data, missing fields, and duplicate entries.
8. Class average with one student versus many students.
9. Edits/deletions followed by persistence round trips.
10. Grade thresholds at 39.99/40, 49.99/50, 59.99/60, 69.99/70.
11. Differences between statement coverage and decision/branch coverage.
12. Whether requirements, design assumptions and real institutional rules diverge.

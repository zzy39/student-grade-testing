# Student Grade Management System

An educational Python project designed as a **system under test** for a Software Testing portfolio. It is not an official University of Edinburgh project, and the example letter grades are **not** the university's marking scheme.

## Setup (Python 3.10+)

```bash
python3 -m venv .venv
source .venv/bin/activate             # Windows: .venv\\Scripts\\activate
python -m pip install -e . -r requirements-dev.txt
```

## Try the software

```bash
python -m gradebook.cli data/sample_grades.csv --out exported.csv
```

## Run example tests

```bash
python -m pytest -v
python -m pytest --cov=gradebook --cov-branch --cov-report=term-missing --cov-report=html
```

The HTML coverage results appear in `htmlcov/index.html`. Coverage is not proof of correctness; analyse missed branches and test effectiveness.

## Functional requirements (starter version)

- **FR1** Create students with nonblank unique IDs and nonblank names.
- **FR2** Define named assessments with weights in `(0,1]`, not exceeding 1 in total.
- **FR3** Record grades in `[0,100]` and reject invalid input.
- **FR4** Calculate weighted totals when assessment weights sum to exactly 1.
- **FR5** For missing student grades, support explicit zero and error policies.
- **FR6** Compute the class average of weighted totals.
- **FR7** Import/export CSV and save/load JSON data.
- **FR8** Provide a minimal CLI for a sample CSV.

## Important design decisions

- Decimal is used for marks and weights to avoid avoidable floating-point rounding.
- The `missing='zero'` policy **does not mean** a blank mark is literally awarded zero by a university; it is a configurable exercise assumption.
- The A/B/C/D/F categories are for demonstration only.
- All student records are local and fictional. Do not put real student personal data in the project.

## Portfolio use

You should run your own tests, document failures accurately, make and justify your own testing decisions, and comply with the course's rules on AI use and attribution. The starter tests are deliberately incomplete and the system is intended to have **testable risk areas**; do not assume it has been fully validated.

See `docs/portfolio-roadmap.md`, `docs/test-case-template.md`, and `docs/test-ideas.md`.

"""Simple command-line demonstration of the gradebook."""
import argparse
from .storage import import_csv, export_csv
from .core import GradebookError


def main():
    parser = argparse.ArgumentParser(description="Student grade management demo")
    parser.add_argument("csv_file", help="Input CSV with columns student_id,name,Exam,Coursework")
    parser.add_argument("--out", default="grades_export.csv")
    args = parser.parse_args()
    try:
        book = import_csv(args.csv_file, {"Exam": "0.6", "Coursework": "0.4"})
        for s in book.students.values():
            print(f"{s.student_id} {s.name}: {book.weighted_total(s.student_id)} ({book.letter_grade(s.student_id)})")
        print("Class average:", book.class_average())
        export_csv(book, args.out)
        print("Exported:", args.out)
    except (GradebookError, OSError, ValueError) as exc:
        parser.exit(1, f"Error: {exc}\n")


if __name__ == "__main__":
    main()

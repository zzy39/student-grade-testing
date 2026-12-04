
from decimal import Decimal
from statistics import median
from time import perf_counter

from gradebook.core import Gradebook


def benchmark(n, repeats=5):
    times = []

    for _ in range(repeats):
        start = perf_counter()

        book = Gradebook()
        book.add_assessment("Exam", Decimal("0.6"))
        book.add_assessment("Coursework", Decimal("0.4"))

        for i in range(n):
            sid = f"S{i:06d}"
            book.add_student(sid, f"Student {i}")
            book.record_grade(sid, "Exam", 80)
            book.record_grade(sid, "Coursework", 90)

        totals = [
            book.weighted_total(sid)
            for sid in book.students
        ]

        elapsed = perf_counter() - start
        assert len(totals) == n
        assert all(total == Decimal("84") for total in totals)
        times.append(elapsed)

    return median(times)


if __name__ == "__main__":
    print("Students,Median seconds")

    for n in (100, 1000, 10000):
        elapsed = benchmark(n)
        print(f"{n},{elapsed:.6f}")


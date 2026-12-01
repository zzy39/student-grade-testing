from gradebook.storage import import_csv, export_csv, save_json, load_json


def test_csv_round_trip(tmp_path):
    source = tmp_path / "input.csv"
    source.write_text("student_id,name,Exam,Coursework\ns01,Alex,80,90\ns02,Sam,,75\n", encoding="utf-8")
    book = import_csv(source, {"Exam": "0.6", "Coursework": "0.4"})
    result = tmp_path / "result.csv"
    export_csv(book, result)
    loaded = import_csv(result, {"Exam": "0.6", "Coursework": "0.4"})
    assert loaded.students["s01"].grades == book.students["s01"].grades
    assert "Exam" not in loaded.students["s02"].grades


def test_json_round_trip(tmp_path):
    source = tmp_path / "input.csv"
    source.write_text("student_id,name,Exam,Coursework\ns01,Alex,80,90\n", encoding="utf-8")
    book = import_csv(source, {"Exam": "0.6", "Coursework": "0.4"})
    dest = tmp_path / "book.json"
    save_json(book, dest)
    loaded = load_json(dest)
    assert loaded.weighted_total("s01") == book.weighted_total("s01")

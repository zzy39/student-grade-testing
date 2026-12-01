"""Additional independent verification examples for portfolio evidence."""
from decimal import Decimal
import pytest
from gradebook.core import Gradebook, GradebookError, Student, Assessment, decimal_number
from gradebook.storage import import_csv, save_json, load_json

@pytest.fixture
def b():
    g=Gradebook(); g.add_assessment('Exam','0.6'); g.add_assessment('Coursework','0.4'); g.add_student('s1','Alex'); return g

@pytest.mark.parametrize('score,valid', [(0,True),(100,True),('0.01',True),('99.99',True),('-0.01',False),('100.01',False),('Infinity',False),('',False)])
def test_score_boundary_partition(b,score,valid):
    if valid:
        b.record_grade('s1','Exam',score)
        assert b.students['s1'].grades['Exam']==Decimal(str(score))
    else:
        with pytest.raises(GradebookError): b.record_grade('s1','Exam',score)

@pytest.mark.parametrize('value', ['0','-0.1','1.01','NaN',True])
def test_invalid_weight_partition(value):
    with pytest.raises(GradebookError): Assessment('X',value)

def test_exact_weight_sum():
    g=Gradebook(); g.add_assessment('A','0.1'); g.add_assessment('B','0.2'); g.add_assessment('C','0.7'); g.add_student('s','A');
    for name in g.assessments: g.record_grade('s',name,'100')
    assert g.weighted_total('s')==Decimal('100.0')

def test_weight_sum_below_one_refused():
    g=Gradebook(); g.add_assessment('A','0.9'); g.add_student('s','A')
    with pytest.raises(GradebookError,match='sum to 1'): g.weighted_total('s')

def test_score_overwrite_and_delete(b):
    b.record_grade('s1','Exam',50); b.record_grade('s1','Exam',75)
    assert b.students['s1'].grades['Exam']==75
    b.delete_grade('s1','Exam')
    with pytest.raises(GradebookError): b.delete_grade('s1','Exam')

def test_student_lifecycle(b):
    b.rename_student('s1',' ALEX ')
    assert b.students['s1'].name=='ALEX'
    b.remove_student('s1')
    with pytest.raises(GradebookError): b.remove_student('s1')

@pytest.mark.parametrize('total,expected', [(70,'A'),(60,'B'),(50,'C'),(40,'D'),(39.99,'F')])
def test_letter_grade_cutoffs(total,expected):
    g=Gradebook();g.add_assessment('Exam',1);g.add_student('s','A');g.record_grade('s','Exam',total)
    assert g.letter_grade('s')==expected

def test_average_two_students(b):
    b.add_student('s2','Sam')
    for sid,score in [('s1',100),('s2',0)]:
        b.record_grade(sid,'Exam',score);b.record_grade(sid,'Coursework',score)
    assert b.class_average()==50

def test_reject_unknown_students_and_assessment(b):
    with pytest.raises(GradebookError):b.record_grade('missing','Exam',20)
    with pytest.raises(GradebookError):b.record_grade('s1','Unknown',20)

def test_csv_reject_header(tmp_path):
    f=tmp_path/'a.csv';f.write_text('id,name,Exam\ns1,Alex,40\n')
    with pytest.raises(GradebookError,match='header'):import_csv(f,{'Exam':1})

def test_csv_reject_duplicate_student(tmp_path):
    f=tmp_path/'a.csv';f.write_text('student_id,name,Exam\ns1,A,20\ns1,B,30\n')
    with pytest.raises(GradebookError,match='Duplicate'):import_csv(f,{'Exam':1})

def test_json_invalid_score_rejected(tmp_path):
    f=tmp_path/'x.json';f.write_text('{"assessments":[{"name":"Exam","weight":"1"}],"students":[{"id":"s","name":"A","grades":{"Exam":"102"}}]}')
    with pytest.raises(GradebookError):load_json(f)

def test_nonstring_student_name_graceful_rejection():
    with pytest.raises(GradebookError):
        Student('s1', None)

def test_truncated_csv_row_rejected_with_domain_error(tmp_path):
    f = tmp_path / "a.csv"
    f.write_text("student_id,name,Exam\ns1\n")

    with pytest.raises(GradebookError):
        import_csv(f, {"Exam": 1})

from app.storage import save_records


def test_records(tmp_path):
    data = tmp_path / "records.csv"   
    assert save_records([{"title": "Dune", "member": "maria", "days_kept": 20}],data) == 1

def test_records_2(tmp_path):
    data = tmp_path / "records.csv"   
    assert save_records([{"title": "Dune", "member": "maria", "days_kept": 20},{"title": "Emma", "member": "nikos", "days_kept": 5},
        {"title": "Ulysses", "member": "maria", "days_kept": 14}],data) == 3

def test_empty_records(tmp_path):
    data = tmp_path / "records.csv"       
    assert save_records([], data) == 0

def test_records_header(tmp_path):
    data = tmp_path / "records.csv"
    save_records([{"title": "Dune", "member": "maria", "days_kept": 20},{"title": "Emma", "member": "nikos", "days_kept": 5},
        {"title": "Ulysses", "member": "maria", "days_kept": 14}],data)
    lines=data.read_text(encoding="utf-8").splitlines()
    assert lines[0] == "title,member,days_kept"
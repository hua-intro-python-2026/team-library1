from app.storage import load_records
def test_load_converts_numbers(tmp_path):
   data = tmp_path / "records.csv"
   data.write_text("title,member,days_kept\nDune,maria,20\nEmma,nikos,5\n", encoding="utf-8")
   assert load_records(data) == [
        {"title": "Dune", "member": "maria", "days_kept": 20},
        {"title": "Emma", "member": "nikos", "days_kept": 5},
    ]


def test_bad_row_is_skipped(tmp_path):
    data = tmp_path / "records.csv"
    data.write_text("title,member,days_kept\nDune,maria,twenty\nEmma,nikos,5\n", encoding="utf-8")
    assert load_records(data) == [
        {"title": "Emma", "member": "nikos", "days_kept": 5},
    ]


def test_only_header_gives_empty_list(tmp_path):
    data = tmp_path / "records.csv"
    data.write_text("title,member,days_kept\n", encoding="utf-8")
    assert load_records(data) == []

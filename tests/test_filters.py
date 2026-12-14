from app.filters import loans_of

def test_two_loans_of_George():
    loans = [
        {"title":"It", "member": "George", "days_kept": 22},
        {"title": "Verity", "member": "Nikos", "days_kept": 7},
        {"title": "Circle", "member": "George", "days_kept": 17},
    ]
    assert[l["title"] for l in loans_of(loans,"George")] == ["It", "Circle"]
def test_member_with_no_loans():
    loans = [{"title": "Verity", "member": "Nikos", "days_kept": 7}]
    assert loans_of(loans, "Maria") == []


def test_empty_list():
    assert loans_of([], "George") == []
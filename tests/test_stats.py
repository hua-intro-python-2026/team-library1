from app.stats import total_late_fees

def test_no_list():
    assert total_late_fees([], 10)==0.0

def test_two_dict_list():
    assert total_late_fees([{"title": "Dune", "member": "maria", "days_kept": 20},
        {"title": "Emma", "member": "nikos", "days_kept": 5}],10)==2

def test_three_dict_list():
    assert total_late_fees([{"title": "Dune", "member": "maria", "days_kept": 20},
        {"title": "Emma", "member": "nikos", "days_kept": 5}, 
        {"title": "Ulysses", "member": "maria", "days_kept": 14}], 10)==2.8

def test_start_fee_list():
    assert total_late_fees([{"title": "Ulysses", "member": "maria", "days_kept": 11}], 10)==0.2

def test_max_fee_list():
    assert total_late_fees([{"title": "Dune", "member": "maria", "days_kept": 35},
        {"title": "Emma", "member": "nikos", "days_kept": 5}],10)==5.0

def test_max_fee_2_list():
    assert total_late_fees([{"title": "Dune", "member": "maria", "days_kept": 36}],10)==5.0

def test_allowed_days_list():
    assert total_late_fees([{"title": "Emma", "member": "nikos", "days_kept": 10}],10)==0.0

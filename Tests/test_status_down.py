import pytest
from hospital import NotToLowerStatusError

def test_status_down(hospital):
    hospital.status_down(1)
    assert hospital.get_status(1) == "Тяжело болен"

def test_status_down_returns_new_status_message(hospital):
    assert hospital.status_down(1) == "Новый статус пациента: 'Тяжело болен'"

def test_status_down_at_min_raises_and_keeps_status(hospital):
    hospital.PATIENTS[1] = 0
    with pytest.raises(NotToLowerStatusError):
        hospital.status_down(1)
    assert hospital.PATIENTS[1] == 0
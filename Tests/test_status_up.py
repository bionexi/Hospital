import pytest
from hospital import NotToRaiseStatusError

def test_status_up(hospital):
    hospital.status_up(1)
    assert hospital.get_status(1) == "Слегка болен"

def test_status_up_returns_new_status_message(hospital):
    assert hospital.status_up(1) == "Новый статус пациента: 'Слегка болен'"


def test_status_up_can_reach_ready_for_discharge(hospital):
    hospital.status_up(1)
    hospital.status_up(1)
    assert hospital.get_status(1) == "Готов к выписке"


def test_status_up_at_max_raises_and_keeps_status(hospital):
    hospital.PATIENTS[1] = 3
    with pytest.raises(NotToRaiseStatusError):
        hospital.status_up(1)
    assert hospital.PATIENTS[1] == 3
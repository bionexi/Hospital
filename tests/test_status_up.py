import pytest
from exceptions import NotToRaiseStatusError

def test_status_up(hospital):
    hospital.status_up(1)
    assert hospital.get_status(1) == "Слегка болен"

def test_status_up_returns_new_status_message(hospital):
    result = hospital.status_up(1)
    assert result == "Новый статус пациента: 'Слегка болен'", "Метод status_up должен возвращать строку с новым статусом"

def test_status_up_can_reach_ready_for_discharge(hospital):
    hospital.status_up(1)
    hospital.status_up(1)
    assert hospital.get_status(1) == "Готов к выписке", "После двух повышений статус должен стать максимальным (Готов к выписке)"

def test_status_up_at_max_raises_and_keeps_status(hospital):
    hospital.PATIENTS[1] = 3
    with pytest.raises(NotToRaiseStatusError):
        hospital.status_up(1)
    assert hospital.PATIENTS[1] == 3, "При попытке повышения максимального статуса статус должен остаться без изменений"
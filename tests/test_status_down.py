import pytest
from exceptions import NotToLowerStatusError

def test_status_down(hospital):
    hospital.status_down(1)
    assert hospital.get_status(1) == "Тяжело болен", "После понижения статуса пациент должен перейти в статус 'Тяжело болен'"

def test_status_down_returns_new_status_message(hospital):
    result = hospital.status_down(1)
    assert result == "Новый статус пациента: 'Тяжело болен'", "Метод status_down должен возвращать строку с новым статусом"

def test_status_down_at_min_raises_and_keeps_status(hospital):
    hospital.PATIENTS[1] = 0
    with pytest.raises(NotToLowerStatusError):
        hospital.status_down(1)
    assert hospital.PATIENTS[1] == 0, "При попытке понижения минимального статуса статус должен остаться без изменений"
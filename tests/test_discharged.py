import pytest
from exceptions import NoPatientError

INITIAL_PATIENTS = 200

def test_delete_patient_returns_message_and_removes(hospital):
    message = hospital.delete_patient(5)
    assert message == "Пациент id:5 выписан из больницы", "Метод delete_patient должен возвращать сообщение о выписке с ID пациента"
    assert 5 not in hospital.PATIENTS, "После выписки пациент должен отсутствовать в словаре пациентов"
    assert len(hospital.PATIENTS) == INITIAL_PATIENTS - 1, "Общее количество пациентов должно уменьшиться на 1"

def test_deleted_patient_is_unknown(hospital):
    hospital.delete_patient(5)
    with pytest.raises(NoPatientError):
        hospital.get_status(5)
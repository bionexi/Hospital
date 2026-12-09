import pytest
from hospital import NoPatientError

INITIAL_PATIENTS = 200

def test_delete_patient_returns_message_and_removes(hospital):
    assert hospital.delete_patient(5) == "Пациент id:5 выписан из больницы"
    assert 5 not in hospital.PATIENTS
    assert len(hospital.PATIENTS) == INITIAL_PATIENTS - 1


def test_deleted_patient_is_unknown(hospital):
    hospital.delete_patient(5)
    with pytest.raises(NoPatientError):
        hospital.get_status(5)
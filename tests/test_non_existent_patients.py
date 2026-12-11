import pytest
from exceptions import NoPatientError

INITIAL_PATIENTS = 200

@pytest.mark.parametrize("patient_id", [0, -1, INITIAL_PATIENTS + 1, 999])
def test_operations_on_unknown_patient_raise(hospital, patient_id: int):
    with pytest.raises(NoPatientError):
        hospital.get_status(patient_id)
    with pytest.raises(NoPatientError):
        hospital.status_up(patient_id)
    with pytest.raises(NoPatientError):
        hospital.status_down(patient_id)
    with pytest.raises(NoPatientError):
        hospital.delete_patient(patient_id)


def test_unknown_patient_error(hospital):
    with pytest.raises(NoPatientError, match="999"):
        hospital.get_status(999)
class NoPatientError(Exception):
    """Ошибка. ID пациента должно быть числом (целым, положительным)"""

class NotToLowerStatusError(Exception):
    """Ошибка. Нельзя понизить самый низкий статус (наши пациенты не умирают)"""

class NotToRaiseStatusError(Exception):
    """"Пациент уже достиг максимального статуса"""

class Hospital:
    def __init__(self):
        self.PATIENTS = {patient_id: 1 for patient_id in range(1, 201)}

    STATUSES = {
        0: "Тяжело болен",
        1: "Болен",
        2: "Слегка болен",
        3: "Готов к выписке"
    }

    def get_status(self, patient_id: int) -> str:
        self.ensure_patient_exists(patient_id)

        status_id = self.PATIENTS[patient_id]
        status_patient = self.STATUSES[status_id]
        return status_patient

    def status_up(self, patient_id: int) -> str:
        self.ensure_patient_exists(patient_id)

        if self.PATIENTS[patient_id] < 3:
            self.PATIENTS[patient_id] += 1
            return f"Новый статус пациента: '{self.get_status(patient_id)}'"

        return "Пациент уже достиг максимального статуса"


    def status_down(self, patient_id: int) -> str:
        self.ensure_patient_exists(patient_id)

        if self.PATIENTS[patient_id] > 0:
            status_id = self.PATIENTS[patient_id]
            self.PATIENTS[patient_id] = status_id - 1
            return f"Новый статус пациента: '{self.get_status(patient_id)}'"

        else:
            return "Ошибка. Нельзя понизить самый низкий статус (наши пациенты не умирают)"

    def delete_patient(self, patient_id: int) -> str:
        self.ensure_patient_exists(patient_id)

        del self.PATIENTS[patient_id]

        return f"Пациент id:{patient_id} выписан из больницы"

    def ensure_patient_exists(self, patient_id):
        if patient_id not in self.PATIENTS:
            raise NoPatientError

    def get_statistics(self) -> str:

        counts = {
            0: 0,
            1: 0,
            2: 0,
            3: 0
        }

        for status in self.PATIENTS.values():
            if status == 0:
                counts[0] += 1
            elif status == 1:
                counts[1] += 1
            elif status == 2:
                counts[2] += 1
            elif status == 3:
                counts[3] += 1

        result = [
            f"В больнице на данный момент находится: {len(self.PATIENTS)} чел., из них:"
        ]

        for status_id, count in counts.items():
            if count > 0:
                result.append(
                    f"- в статусе {self.STATUSES[status_id]}: {count} чел."
                )

        return "\n".join(result)
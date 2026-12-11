INITIAL_PATIENTS = 200
def test_acceptance(hospital):
    hospital.get_status(1)
    assert hospital.get_status(1) == "Болен", "Начальный статус пациента 1 должен быть 'Болен'"

    hospital.status_up(2)
    assert hospital.get_status(2) == "Слегка болен", "После повышения статус пациента 2 должен стать 'Слегка болен'"

    hospital.status_down(3)
    assert hospital.get_status(3) == "Тяжело болен", "После понижения статус пациента 3 должен стать 'Тяжело болен'"

    message = hospital.delete_patient(4)
    assert message == "Пациент id:4 выписан из больницы", "Пациент 4 должен быть успешно выписан"

    stats = hospital.get_statistics()
    assert stats.startswith(f"В больнице на данный момент находится: {INITIAL_PATIENTS - 1} чел., из них:"), "В статистике должно быть на одного пациента меньше"
    assert "- в статусе Тяжело болен: 1 чел." in stats, "После операций статистика должна отразить изменения"
    assert "- в статусе Болен: 197 чел." in stats, "Оставшиеся пациенты должны быть в статусе 'Болен'"
    assert "- в статусе Слегка болен: 1 чел." in stats, "Статистика должна показать одного пациента со статусом 'Слегка болен'"
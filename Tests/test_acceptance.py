def test_acceptance(hospital):

    hospital.get_status(1)
    assert hospital.get_status(1) == "Болен"

    hospital.status_up(2)
    assert hospital.get_status(2) == "Слегка болен"

    hospital.status_down(3)
    assert hospital.get_status(3) == "Тяжело болен"

    assert hospital.delete_patient(4) == "Пациент id:4 выписан из больницы"

    stats = hospital.get_statistics()
    print(stats)
    assert stats.startswith(f"В больнице на данный момент находится: 199 чел., из них:")
    assert "Тяжело болен: 1 чел" in stats
    assert "- в статусе Болен: 197 чел." in stats
    assert "Слегка болен: 1 чел" in stats


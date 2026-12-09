INITIAL_PATIENTS = 200

def test_statistics_initial_output(hospital):
    stats = hospital.get_statistics()
    assert stats.startswith(f"В больнице на данный момент находится: {INITIAL_PATIENTS} чел., из них:")
    assert "- в статусе Болен: 200 чел." in stats
    assert "Тяжело болен" not in stats
    assert "Слегка болен" not in stats
    assert "Готов к выписке" not in stats

def test_statistics_reflects_changes(hospital):
    hospital.PATIENTS[1] = 3
    hospital.PATIENTS[2] = 0
    hospital.PATIENTS[3] = 2
    stats = hospital.get_statistics()
    assert "- в статусе Готов к выписке: 1 чел." in stats
    assert "- в статусе Тяжело болен: 1 чел." in stats
    assert "- в статусе Слегка болен: 1 чел." in stats
    assert "- в статусе Болен: 197 чел." in stats

import questionary
from hospital import Hospital


def main():
    hospital = Hospital()

    def get_patient_id() -> int:
        while True:
            try:
                return int(input("Введите ID пациента: "))
            except ValueError:
                print("Ошибка: ID должен быть числом. Попробуйте ещё раз.")

    while True:
        choice = questionary.select(
            "Выберите действие:",
            choices=[
                "Получить статус пациента",
                "Повысить статус пациента",
                "Понизить статус пациента",
                "Выписать пациента",
                "Статистика больницы",
                "Завершить программу"
            ]
        ).ask()

        if choice is None:
            print("Программа завершена")
            break

        match choice:
            case "Статистика больницы":
                print(hospital.get_statistics())

            case "Получить статус пациента":
                patient_id = get_patient_id()
                print(hospital.get_status(patient_id))

            case "Повысить статус пациента":
                patient_id = get_patient_id()

                if hospital.get_status(patient_id) == "Готов к выписке":
                    agree = input("Хотите выписать пациента? (да/нет) ").strip().lower()

                    if agree == "да":
                        print(hospital.delete_patient(patient_id))
                    elif agree == "нет":
                        print("Пациент остался в больнице")
                    else:
                        print("Команда нераспознана")
                else:
                    print(hospital.status_up(patient_id))

            case "Понизить статус пациента":
                patient_id = get_patient_id()
                print(hospital.status_down(patient_id))

            case "Выписать пациента":
                patient_id = get_patient_id()
                print(hospital.delete_patient(patient_id))

            case "Завершить программу":
                print("Программа завершена")
                break


if __name__ == "__main__":
    main()

class NoPatientError(Exception):
    """Пациента с таким ID не существует"""

class NotToLowerStatusError(Exception):
    """Ошибка. Нельзя понизить самый низкий статус (наши пациенты не умирают)"""

class NotToRaiseStatusError(Exception):
    """Пациент уже достиг максимального статуса"""

class UserInputError(Exception):
    """Пользователь ввёл недопустимое значение"""
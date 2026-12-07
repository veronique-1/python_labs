from datetime import date

STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")


def validate_student(rec: dict) -> None:
    """Проверяет набор ключей и значения записи студента.
    
    Вызывает ValueError, если запись некорректна.
    """
    if not isinstance(rec, dict):
        raise ValueError("Запись студента должна быть словарем")

    # Проверка ровно набора ключей
    # Проверка ровно набора ключей
    if set(rec) != set(STUDENT_FIELDS):
        missing = [key for key in STUDENT_FIELDS if key not in rec]
        extra = [key for key in rec if key not in STUDENT_FIELDS]
        
        error_msg = "Неверный набор полей"
        if missing:
            error_msg += f": отсутствуют {missing}"
        if extra:
            error_msg += f": лишние {extra}"
            
        raise ValueError(error_msg)

    # Валидация ФИО и группы
    for field in ("fio", "group"):
        value = rec[field]
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{field}: ожидается непустая строка")

    # Валидация даты рождения
    birthdate = rec["birthdate"]
    if not isinstance(birthdate, str):
        raise ValueError("birthdate: ожидается строка в формате YYYY-MM-DD")
    try:
        birthday = date.fromisoformat(birthdate)
    except ValueError:
        raise ValueError("birthdate: ожидается существующая дата в формате YYYY-MM-DD")

    if birthday.isoformat() != birthdate:
        raise ValueError("birthdate: ожидается строгий формат YYYY-MM-DD")

    if birthday > date.today():
        raise ValueError("birthdate: дата рождения не может быть в будущем")

    # Валидация среднего балла
    gpa = rec["gpa"]
    if isinstance(gpa, bool) or not isinstance(gpa, (int, float)):
        raise ValueError("gpa: ожидается число (int или float), не bool")
    if not 0 <= gpa <= 5:
        raise ValueError("gpa: средний балл должен быть от 0 до 5")


def make_student(fio: str, birthdate: str, group: str, gpa: float) -> dict:
    """Создает проверенную запись студента."""
    # if isinstance(gpa, bool):
    #     raise ValueError("gpa: ожидается число (int или float), не bool")
    
    # # Пытаемся привести gpa к float (если пришла строка с числом)
    # try:
    #     gpa_float = float(gpa)
    # except (ValueError, TypeError):
    #     raise ValueError("gpa: невозможно преобразовать в число")

    rec = {
        "fio": fio.strip() if isinstance(fio, str) else fio,
        "birthdate": birthdate.strip() if isinstance(birthdate, str) else birthdate,
        "group": group.strip() if isinstance(group, str) else group,
        "gpa": gpa_float
    }
    validate_student(rec)
    return rec


def student_age(rec: dict, today: date = None) -> int:
    """Вычисляет количество полных лет на указанную дату."""
    validate_student(rec)
    
    if today is None:
        today = date.today()
    if not isinstance(today, date):
        raise ValueError("today: ожидается объект date")

    birthday = date.fromisoformat(rec["birthdate"])
    
    if today < birthday:
        raise ValueError("today: дата расчета не может быть раньше даты рождения")

    age = today.year - birthday.year
    # Корректировка, если день рождения в этом году еще не наступил
    if (today.month, today.day) < (birthday.month, birthday.day):
        age -= 1
    return age


def format_student(rec: dict) -> str:
    """Форматирует запись в читаемую строку с инициалами, возрастом и GPA."""
    validate_student(rec)
    
    fio_parts = rec["fio"].split()
    surname = fio_parts[0].capitalize()
    initials = "".join(f"{part[0].upper()}." for part in fio_parts[1:])
    
    age = student_age(rec)
    return f"{surname} {initials} ({rec['group']}), {age} лет, GPA {rec['gpa']:.2f}"


def student_to_dict(rec: dict) -> dict:
    """Возвращает копию записи для сериализации."""
    validate_student(rec)
    # Явное создание словаря с нужными ключами для независимости
    return {field: rec[field] for field in STUDENT_FIELDS}


def student_from_dict(d: dict) -> dict:
    """Десериализует словарь, приводит типы и проверяет запись."""
    if not isinstance(d, dict):
        raise ValueError("Ожидался словарь для десериализации студента")

    # СНАЧАЛА строго проверяем исходный словарь (отловит лишние ключи вроде "phone")
    validate_student(d)

    # Если проверка прошла, теперь безопасно собираем запись.
    # make_student еще раз приведет gpa к float и провалидирует.
    return make_student(
        d["fio"], 
        d["birthdate"], 
        d["group"], 
        d["gpa"]
    )

if __name__ == "__main__":

    student = make_student("Рудь Вероника Юрьевна", "2008-07-31", "БИВТ-26-6-3", 4.7)
    print("Создан студент:", student)

    print("Форматирование:", format_student(student))

    print("Возраст:", student_age(student))

    print("Попытка создать студента с GPA = 7:")
    try:
        make_student("Ангелина Владимировна", "2008-10-01", "БИВТ-26-6-1", 7.0)
    except ValueError as e:
        print(f"Перехвачена ошибка: {e}")

# python3 -m src.lab08.models
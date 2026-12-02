# python_labs
# ЛР8 – Модель данных без классов: запись Student как словарь, валидация и сериализация

> JSON (JavaScript Object Notation) 

# A. src/lab08/models.py

| Поле | Тип | Условия |
| --- | --- | --- |
| `fio` | `str` | Непустая строка после `strip()` |
| `birthdate` | `str` | Существующая дата строго в формате `YYYY-MM-DD`, не в будущем |
| `group` | `str` | Непустая строка после `strip()` |
| `gpa` | `float` | Число от 0 до 5 включительно; входной `int` преобразуется в `float`, `bool` запрещён |
```python 
from datetime import date

STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")
```

`validate_student(rec: dict) -> None` — «ОТК» (отдел технического контроля). Проверяет, что словарь содержит ровно 4 нужных ключа, что ФИО и группа — непустые строки, что дата — реально существующая, не из будущего и в строгом формате YYYY-MM-DD, а gpa — это число (не bool) от 0 до 5. Если что-то не так — вызывает ValueError.
```python 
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
```

`make_student(fio, birthdate, group, gpa) -> dict` — «Конструктор». Собирает словарь студента из переданных аргументов. Заодно чистит пробелы по краям у ФИО/группы (.strip()), приводит gpa к float и прогоняет результат через validate_student. Возвращает готовую запись.
```python 
def make_student(fio: str, birthdate: str, group: str, gpa: float) -> dict:
    """Создает проверенную запись студента."""
    if isinstance(gpa, bool):
        raise ValueError("gpa: ожидается число (int или float), не bool")
    
    # Пытаемся привести gpa к float (если пришла строка с числом)
    try:
        gpa_float = float(gpa)
    except (ValueError, TypeError):
        raise ValueError("gpa: невозможно преобразовать в число")

    rec = {
        "fio": fio.strip() if isinstance(fio, str) else fio,
        "birthdate": birthdate.strip() if isinstance(birthdate, str) else birthdate,
        "group": group.strip() if isinstance(group, str) else group,
        "gpa": gpa_float
    }
    validate_student(rec)
    return rec
```

`student_age(rec: dict, today: date = None) -> int` — «Калькулятор возраста». Считает количество полных лет. Если день рождения в текущем году еще не наступил — вычитает один год. Может принимать конкретную дату today (для тестов), по умолчанию берет сегодняшнюю.
```python 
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
```

`format_student(rec: dict) -> str` — «Красиво оформитель». Превращает словарь в читаемую строку для вывода (например, Иванов И.И. (БИВТ-26-6-1), 19 лет, GPA 4.30). Берет первую букву отчества/имени для инициалов и подтягивает возраст.
```python 
def format_student(rec: dict) -> str:
    """Форматирует запись в читаемую строку с инициалами, возрастом и GPA."""
    validate_student(rec)
    
    fio_parts = rec["fio"].split()
    surname = fio_parts[0].capitalize()
    initials = "".join(f"{part[0].upper()}." for part in fio_parts[1:])
    
    age = student_age(rec)
    return f"{surname} {initials} ({rec['group']}), {age} лет, GPA {rec['gpa']:.2f}"
```

`student_to_dict(rec: dict) -> dict` — «Копировальщик (на экспорт)». Возвращает независимую копию записи (только с нужными ключами). Нужна, чтобы при сериализации в JSON мы случайно не изменили исходный словарь в памяти.
```python 
def student_to_dict(rec: dict) -> dict:
    """Возвращает копию записи для сериализации."""
    validate_student(rec)
    # Явное создание словаря с нужными ключами для независимости
    return {field: rec[field] for field in STUDENT_FIELDS}
```

`student_from_dict(d: dict) -> dict` — «Строгий переводчик (на импорт)». Принимает словарь (например, прочитанный из JSON) и сразу передает его в validate_student. Это гарантирует, что в программу не попадут данные с лишними ключами (например, "phone") или отсутствующими полями. Если проверка прошла успешно, функция извлекает нужные поля и собирает запись через make_student.
```python 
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
```
## Реализация models.py:
![фото](../../images/lab08/k.png)

# B. src/lab08/serialize.py

```python
import json
from pathlib import Path
from src.lab08.models import student_from_dict, student_to_dict
```

`students_to_json(students, path) -> None` — «Экспортер». Принимает список словарей-студентов и путь к файлу. Прогоняет каждую запись через student_to_dict (чтобы отсечь лишнее и сделать независимые копии) и сохраняет всё в JSON-файл с кодировкой UTF-8, красивыми отступами (indent=2) и без экранирования русских букв (ensure_ascii=False).
```python
def students_to_json(students: list[dict], path: str | Path) -> None:
    """Сохраняет список записей студентов в JSON-файл.
    
    Использует кодировку UTF-8, отступ в 2 пробела и не экранирует кириллицу.
    """
    data = [student_to_dict(student) for student in students]
    with Path(path).open("w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)
```

`students_from_json(path, on_error="strict") -> list[dict]` — «Импортер с фильтром». Читает JSON-файл, проверяет, что внутри массив, и прогоняет каждую запись через student_from_dict (из Модуля А). Умеет работать в двух режимах:
- strict (по умолчанию) — при первой же битой записи падает с ValueError, указывая её номер и причину.
- skip — битые записи пропускает, а в конце выводит в консоль отчет, сколько записей было отброшено и почему.
```python
def students_from_json(path: str | Path, on_error: str = "strict") -> list[dict]:
    """Читает JSON-файл и возвращает список проверенных записей.
    
    Параметр on_error определяет политику обработки битых записей:
      - "strict": при первой же ошибке вызывает ValueError с номером записи и причиной.
      - "skip": битые записи пропускаются, в конце выводится отчет в консоль.
    """
    with Path(path).open(encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, list):
        raise ValueError("В JSON ожидается массив студентов")

    students = []
    errors = []

    for number, record in enumerate(data, start=1):
        try:
            student = student_from_dict(record)
            students.append(student)
        except ValueError as exc:
            if on_error == "strict":
                raise ValueError(f"Запись {number} некорректна: {exc}") from exc
            elif on_error == "skip":
                errors.append((number, str(exc)))
            else:
                raise ValueError(f"Неизвестная политика обработки: {on_error}")

    if on_error == "skip" and errors:
        print(f"\n[ВНИМАНИЕ] Пропущено битых записей: {len(errors)}")
        for idx, msg in errors:
            print(f"  - Запись #{idx}: {msg}")

    return students
```
## Реализация serialize.py:

### Политика обработки битых записей

В функции `students_from_json` реализован параметр `on_error`, который позволяет выбрать одну из двух политик:

-  **`strict` (по умолчанию):** Программа работает по принципу «всё или ничего». При обнаружении первой же некорректной записи выбрасывается исключение `ValueError` с указанием номера записи и конкретной причины. Это гарантирует, что в программу не попадут неверные данные.
-  **`skip`:** Программа пропускает битые записи, продолжая обработку остальных. В конце в консоль выводится отчет: сколько записей было пропущено и по какой причине каждая из них отброшена. Это удобно для обработки «грязных» файлов, где нужно спасти максимум полезных данных.

```python
if __name__ == "__main__":
    # Примеры запуска для демонстрации в README
    input_file = "data/lab08/students_input.json"
    output_file = "data/lab08/students_output.json"
    bad_file = "data/lab08/students_bad.json"

    print(f"1. Чтение из {input_file} и сохранение в {output_file}:")
    try:
        students_list = students_from_json(input_file)
        print(f"Успешно загружено записей: {len(students_list)}")
        students_to_json(students_list, output_file)
        print("Сохранение прошло успешно.")
    except Exception as e:
        print(f"Ошибка: {e}")

    print(f"\n2. Попытка загрузить файл с ошибками (strict) ({bad_file}):")
    try:
        students_from_json(bad_file, on_error="strict")
    except ValueError as e:
        print(f"Ошибка: {e}")

    print(f"\n3. Попытка загрузить файл с ошибками (skip) ({bad_file}):")
    try:
        students_list = students_from_json(bad_file, on_error="skip")
        print(f"Успешно загружено корректных записей: {len(students_list)}")
    except ValueError as e:
        print(f"Ошибка: {e}")

# python3 -m src.lab08.serialize
```

[Входной JSON](/data/lab08/students_input.json) -> [Полученный JSON](/data/lab08/students_output.json)
```text
До: 'gpa': 4
После: 'gpa': 4.0
```
### Пример файла `students_bad.json`:
```python
[
  {
    "fio": "Сидоров Сидор Сидорович",
    "birthdate": "2009-02-30",
    "group": "БИВТ-26-6-1",
    "gpa": 4.5
  },
  {
    "fio": "Смирнова Анна Алексеевна",
    "birthdate": "2008-08-15",
    "group": "ББИ-26-6-2",
    "gpa": 7.5
  },
  {
    "fio": "Кузнецов Олег Петрович",
    "birthdate": "2009-12-10",
    "group": "БПМ-26-6-3",
    "gpa": 4.0,
    "phone": "+7-999-123-45-67"
  }
]
```
Почему именно эти ошибки?
- Первая запись (Сидоров): Дата 2009-02-30. Февраль не может иметь 30 дней. Наш код использует date.fromisoformat, который сразу это заметит и выдаст ошибку.
- Вторая запись (Смирнова): gpa: 7.5. Балл превышает максимально допустимый (5). Валидация это отловит.
- Третья запись (Кузнецов): Добавлен лишний ключ "phone". Валидация в models.py проверяет set(rec) != set(STUDENT_FIELDS) и выдаст ошибку о лишних полях.

Если запустить скрипт, в режиме strict он упадет на первой же записи, а в режиме skip — выведет красивый отчет по всем трем ошибкам, как показано на скриншоте ниже

![фото](../../images/lab08/k1.png)

![фото](../../images/lab08/kotik.JPG)
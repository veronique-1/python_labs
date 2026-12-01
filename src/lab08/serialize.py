import json
from pathlib import Path
from src.lab08.models import student_from_dict, student_to_dict


def students_to_json(students: list[dict], path: str | Path) -> None:
    """Сохраняет список записей студентов в JSON-файл.
    
    Использует кодировку UTF-8, отступ в 2 пробела и не экранирует кириллицу.
    """
    data = [student_to_dict(student) for student in students]
    with Path(path).open("w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)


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
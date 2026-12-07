# ЛР9 — «База данных» на CSV: CRUD-функции над students.csv и CLI

> CRUD — стандартный набор операций:
>| Операция | Назначение                       |
>|----------|----------------------------------|
>| Create   | Добавление записи                |
>| Read     | Получение списка / поиск         |
>| Update   | Изменение существующей записи    |
>| Delete   | Удаление                         |

# src/lab09/group.py

```python
import csv
from pathlib import Path
from src.lab08.models import (
    STUDENT_FIELDS,
    student_from_dict,
    validate_student,
)

HEADER = STUDENT_FIELDS


def ensure_storage(path: str | Path) -> None:
    """Создать CSV с заголовком, если файла нет."""
    path = Path(path)
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=HEADER)
            writer.writeheader()


def load_students(path: str | Path) -> list[dict]:
    """Прочитать и проверить всех студентов из файла."""
    ensure_storage(path)
    students = []
    with Path(path).open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        if reader.fieldnames != list(HEADER):
            raise ValueError("CSV: нужен заголовок fio, birthdate, group, gpa")
        for number, raw in enumerate(reader, start=1):
            try:
                # ВАЖНО: CSV отдает все как строки. Приводим gpa к float!
                raw["gpa"] = float(raw["gpa"])
                student = student_from_dict(raw)
            except (ValueError, TypeError) as error:
                raise ValueError(f"Запись {number}: {error}") from error
            students.append(student)
    return students


def save_students(path: str | Path, students: list[dict]) -> None:
    """Перезаписать CSV проверенными записями."""
    for student in students:
        validate_student(student)
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(students)
```
### Служебные функции
> Эти функции отвечают за работу с файловой системой: создание базы, чтение и запись. Они не меняют данные, а лишь обеспечивают их хранение.

- ensure_storage(path) — «Инициализатор». Проверяет, существует ли CSV-файл. Если нет — создаёт все недостающие папки (через mkdir(parents=True, exist_ok=True)) и создаёт файл, записывая в него только строку-заголовок (fio,birthdate,group,gpa).

- load_students(path) — «Читатель». Открывает CSV через csv.DictReader. Проверяет, что заголовок совпадает с STUDENT_FIELDS. Важный нюанс: так как CSV хранит все данные как строки, функция принудительно приводит raw["gpa"] = float(raw["gpa"]) перед вызовом student_from_dict из ЛР8. Если файла нет — вызывает ensure_storage и возвращает пустой список.

- save_students(path, students) — «Записыватель». Принимает список проверенных словарей. Перепроверяет каждую запись через validate_student (защита от записи мусора). Затем полностью перезаписывает файл через csv.DictWriter, записывая заголовок и все строки.
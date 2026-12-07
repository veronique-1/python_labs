# ЛР9 — «База данных» на CSV: CRUD-функции над students.csv и CLI

> CRUD — стандартный набор операций:
>| Операция | Назначение                       |
>|----------|----------------------------------|
>| Create   | Добавление записи                |
>| Read     | Получение списка / поиск         |
>| Update   | Изменение существующей записи    |
>| Delete   | Удаление                         |

# Задание A. src/lab09/group.py

### Служебные функции ⬇
> Эти функции отвечают за работу с файловой системой: создание базы, чтение и запись. Они не меняют данные, а лишь обеспечивают их хранение.

- ensure_storage(path) — «Инициализатор». Проверяет, существует ли CSV-файл. Если нет — создаёт все недостающие папки (через mkdir(parents=True, exist_ok=True)) и создаёт файл, записывая в него только строку-заголовок (fio,birthdate,group,gpa).

- load_students(path) — «Читатель». Открывает CSV через csv.DictReader. Проверяет, что заголовок совпадает с STUDENT_FIELDS. Важный нюанс: так как CSV хранит все данные как строки, функция принудительно приводит raw["gpa"] = float(raw["gpa"]) перед вызовом student_from_dict из ЛР8. Если файла нет — вызывает ensure_storage и возвращает пустой список.

- save_students(path, students) — «Записыватель». Принимает список проверенных словарей. Перепроверяет каждую запись через validate_student (защита от записи мусора). Затем полностью перезаписывает файл через csv.DictWriter, записывая заголовок и все строки.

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

### CRUD-операции ⬇
> Это ядро программы — четыре базовые операции над данными (Create, Read, Update, Delete). Каждая из них работает по схеме «загрузить → изменить → сохранить».

- add_student(path, student) (Create) — валидирует запись. Загружает текущий список, проверяет на дубликаты (если студент с таким ФИО уже есть — выбрасывает ValueError), добавляет в конец и сохраняет. Ничего не возвращает.

- list_students(path, sort_by=None) (Read) — загружает всех студентов. Если передан sort_by («fio» или «gpa»), сортирует список через sorted() с нужным ключом. Если sort_by неизвестен — выбрасывает ValueError.

- find_students(path, substr) (Read) — загружает всех студентов и возвращает только тех, у кого подстрока substr входит в ФИО без учёта регистра (используется .casefold()).

- remove_student(path, fio) (Delete) — загружает список, оставляет в нём только тех, чьё ФИО не совпадает с переданным. Возвращает количество удалённых записей (разницу между длиной старого и нового списков).

- update_student(path, fio, **fields) (Update) — ищет первую запись с указанным ФИО. Если находит — обновляет переданные поля (ключи проверяются на наличие в STUDENT_FIELDS, иначе KeyError), валидирует результат и сохраняет. Возвращает True при успехе и False, если запись не найдена.

```python
def add_student(path: str | Path, student: dict) -> None:
    """Добавить студента. Запрещает дубликаты по ФИО."""
    validate_student(student)
    students = load_students(path)
    
    # Проверка на дубликат
    for existing in students:
        if existing["fio"] == student["fio"]:
            raise ValueError(f"Студент с ФИО «{student['fio']}» уже существует в базе")
            
    students.append(student)
    save_students(path, students)


def list_students(path: str | Path, sort_by: str | None = None) -> list[dict]:
    """Вернуть студентов с необязательной сортировкой."""
    if sort_by not in (None, "fio", "gpa"):
        raise ValueError("sort_by: допустимы fio, gpa или None")
    students = load_students(path)
    if sort_by is not None:
        students = sorted(students, key=lambda student: student[sort_by])
    return students


def find_students(path: str | Path, substr: str) -> list[dict]:
    """Найти по подстроке ФИО без учёта регистра."""
    students = load_students(path)
    query = substr.casefold()
    return [student for student in students if query in student["fio"].casefold()]


def remove_student(path: str | Path, fio: str) -> int:
    """Удалить все записи с указанным ФИО, вернуть количество удалённых."""
    students = load_students(path)
    remaining = [student for student in students if student["fio"] != fio]
    removed = len(students) - len(remaining)
    if removed:
        save_students(path, remaining)
    return removed


def update_student(path: str | Path, fio: str, **fields) -> bool:
    """Обновить первую запись с указанным ФИО. Вернуть True, если обновлено."""
    for field in fields:
        if field not in HEADER:
            raise KeyError(field)
    students = load_students(path)
    for index, student in enumerate(students):
        if student["fio"] == fio:
            updated = dict(student)
            updated.update(fields)
            validate_student(updated)
            students[index] = updated
            save_students(path, students)
            return True
    return False
```
### Валидация
> В этой лабораторной валидация работает на двух уровнях: проверка самого файла и проверка каждой записи.

- Проверка заголовка CSV — в функции load_students перед чтением строк проверяется, что reader.fieldnames совпадает с list(STUDENT_FIELDS). Если заголовка нет или он неверный (например, кто-то переименовал колонки) — выбрасывается ValueError. Это защищает от чтения чужих или испорченных файлов.

- Приведение gpa к числу — так как CSV возвращает всё как строки, в load_students перед валидацией выполняется raw["gpa"] = float(raw["gpa"]). Это необходимо, потому что validate_student из ЛР8 ожидает число (int или float), а не строку.

- Проверка каждой записи — при чтении (load_students) каждая строка передаётся в student_from_dict из ЛР8 (там происходит полная валидация и приведение типов). При записи (save_students, add_student, update_student) используется validate_student. Это гарантирует, что в базе не окажется неверной даты, пустого ФИО или gpa вне диапазона 0–5.

### Небольшое тестирование. test_lab09.py 💞
```python
from src.lab09.group import ensure_storage, add_student

path = 'data/lab09/students.csv'
ensure_storage(path)

add_student(path, {
    'fio': 'Иванов Иван',
    'birthdate': '2007-10-10',
    'group': 'БИВТ-26-6-1',
    'gpa': 4.3
})
print('Первый добавлен')

try:
    add_student(path, {
        'fio': 'Иванов Иван',
        'birthdate': '2008-01-01',
        'group': 'БИВТ-26-6-2',
        'gpa': 4.5
    })
except ValueError as e:
    print('Ошибка (как и ожидалось):', e)

# python3 -m src.lab09.test_lab09
```
![фото](../../images/lab09/test_lab09.png)
# ЛР10 — Структуры данных: Stack, Queue, Linked List и бенчмарки

## ❤️ Краткая теория 

### 1. Стек (Stack)
**Принцип:** *LIFO (Last In, First Out)* — «последним пришёл, первым ушёл». Элементы добавляются и извлекаются с одного конца (вершины).

**Реализация:** обычный `list`. Вершина стека — последний элемент (`st[-1]`), поэтому `append` и `pop` с конца работают за амортизированное `O(1)`.

**Типичные применения:** история действий (undo/redo), обход графа/дерева в глубину (DFS), парсинг выражений и проверка скобочных последовательностей.

### 2. Очередь (Queue)
**Принцип:** *FIFO (First In, First Out)* — «первым пришёл, первым ушёл». Элементы добавляются в конец, а извлекаются из начала.

**Реализация:** `collections.deque`. Добавление справа (`append`) и извлечение слева (`popleft`) выполняются за `O(1)`.

**Почему не `list`:** извлечение первого элемента через `list.pop(0)` требует сдвига всех оставшихся элементов в памяти, что даёт `O(n)` на каждую операцию.

**Типичные применения:** обработка задач по очереди (job queue), обход в ширину (BFS), буферы (сетевые, файловые, очереди сообщений).

### 3. Связный список (Linked List)
**Структура:** цепочка узлов `Node`. Каждый узел хранит значение (`value`) и ссылку на следующий узел (`next`), у последнего узла `next = None`. Весь список задаётся ссылкой на первый узел — голову (`head`).

**Основные идеи:** узлы лежат в памяти где угодно и связаны ссылками, а не непрерывным блоком.

**Плюсы:**
- вставка в начало (`ll_prepend`) — `O(1)` (достаточно перенаправить одну ссылку и вернуть новую голову);
- удаление из середины не требует сдвига элементов.

**Минусы:**
- доступ по индексу `i` — `O(n)` (нужно идти от головы по ссылкам);
- нет быстрого доступа к предыдущему узлу (в односвязном списке).

**Важное правило:** функции, которые могут изменить голову (`ll_prepend`, `ll_append`, `ll_insert`, `ll_remove`, `ll_reverse`), **возвращают новую голову**. Вызывать их нужно как `head = ll_prepend(head, x)`.

## 🥞 src/lab10/structures.py (structures = «структуры (данных)» — стек и очередь)

``` python
from collections import deque


# ----------------------------- СТЕК ---------------------------------

def stack_push(st: list, item) -> None:
    """Добавить элемент на вершину стека. O(1) амортизированно."""
    st.append(item)


def stack_pop(st: list):
    """Снять и вернуть верхний элемент стека. O(1).

    Если стек пуст — бросает IndexError с понятным сообщением.
    """
    if not st:
        raise IndexError("Нельзя снять элемент с пустого стека")
    return st.pop()


def stack_peek(st: list):
    """Вернуть верхний элемент без удаления. O(1).

    Для пустого стека возвращает None (см. README).
    """
    return st[-1] if st else None


def stack_is_empty(st: list) -> bool:
    """True, если стек пуст. O(1)."""
    return not st


# ----------------------------- ОЧЕРЕДЬ ------------------------------

def queue_enqueue(q: deque, item) -> None:
    """Добавить элемент в конец очереди. O(1)."""
    q.append(item)


def queue_dequeue(q: deque):
    """Извлечь и вернуть первый элемент очереди. O(1).

    Если очередь пуста — бросает IndexError с понятным сообщением.
    """
    if not q:
        raise IndexError("Нельзя извлечь элемент из пустой очереди")
    return q.popleft()


def queue_peek(q: deque):
    """Вернуть первый элемент без удаления. O(1).

    Для пустой очереди возвращает None (см. README).
    """
    return q[0] if q else None


def queue_is_empty(q: deque) -> bool:
    """True, если очередь пуста. O(1)."""
    return not q


# ------------------------- ПРОВЕРКА СКОБОК --------------------------

def is_balanced(s: str) -> bool:
    """Проверить правильность скобочной последовательности. O(n).

    Учитываются только скобки () [] {}; остальные символы игнорируются.
    Решение — один проход со стеком.

    >>> is_balanced("([]{})")
    True
    >>> is_balanced("([)]")
    False
    >>> is_balanced("((")
    False
    >>> is_balanced("")
    True
    """
    closing = {")": "(", "]": "[", "}": "{"}
    st = []
    for ch in s:
        if ch in "([{":
            stack_push(st, ch)
        elif ch in closing:
            # сначала проверяем пустоту, потом peek,
            # чтобы не снять скобку с пустого стека
            if stack_is_empty(st) or stack_peek(st) != closing[ch]:
                return False
            stack_pop(st)
    return stack_is_empty(st)


# --------------------------- ДЕМОНСТРАЦИЯ ---------------------------

def main() -> None:
    """Ручная проверка всех функций — удобно для скриншота."""
    print("=== СТЕК ===")
    st = []
    print("пуст:", stack_is_empty(st))
    for x in (1, 2, 3):
        stack_push(st, x)
    print("после push 1,2,3:", st)
    print("peek:", stack_peek(st))
    print("pop:", stack_pop(st), "->", st)
    print("peek пустого:", stack_peek([]))
    try:
        stack_pop([])
    except IndexError as e:
        print("pop пустого -> IndexError:", e)

    print("\n=== ОЧЕРЕДЬ ===")
    q = deque()
    print("пуста:", queue_is_empty(q))
    for x in (4, 5, 6):
        queue_enqueue(q, x)
    print("после enqueue 4,5,6:", list(q))
    print("peek:", queue_peek(q))
    print("dequeue:", queue_dequeue(q), "->", list(q))
    print("peek пустой:", queue_peek(deque()))
    try:
        queue_dequeue(deque())
    except IndexError as e:
        print("dequeue пустой -> IndexError:", e)

    print("\n=== СКОБКИ ===")
    for s in ("([]{})", "([)]", "((", "", "a*(b)*[c]", ")("):
        print(f"{s!r} -> {is_balanced(s)}")


if __name__ == "__main__":
    main()

# python3 -m src.lab10.structures
```
| Функция | Что делает | Сложность |
| --- | --- | --- |
| `stack_push(st, item)` | Добавляет элемент на вершину. | `O(1)` амортизированно |
| `stack_pop(st)` | Снимает элемент с вершины и возвращает его. | `O(1)` амортизированно |
| `stack_peek(st)` | Возвращает элемент с вершины без удаления. | `O(1)` |
| `stack_is_empty(st)` | Проверяет, пуст ли стек. | `O(1)` |
| `queue_enqueue(q, item)` | Добавляет элемент в конец очереди. | `O(1)` |
| `queue_dequeue(q)` | Извлекает и возвращает первый элемент. | `O(1)` |
| `queue_peek(q)` | Возвращает первый элемент без удаления. | `O(1)` |
| `queue_is_empty(q)` | Проверяет, пуста ли очередь. | `O(1)` |
| `is_balanced(s)` | Проверяет вложенность скобок `()`, `[]`, `{}` одним проходом со стеком. Остальные символы пропускает. | `O(n)` по времени и памяти в худшем случае |

> **Примечание:** для пустого контейнера `stack_peek` и `queue_peek` возвращают `None`, а `stack_pop` и `queue_dequeue` выбрасывают `IndexError` с понятным сообщением.

![фото](../../images/lab10/image1.png)
`is_balanced(s)` проверяет правильность вложенности скобок `()`, `[]`, `{}` за один проход со стеком (остальные символы пропускаются): открывающие кладутся в стек, при закрывающей проверяется и снимается парная вершина, в конце стек должен быть пуст.

## 🚂 src/lab10/linked_list.py (linked list = «связный список»)

``` python
"""
Список задаётся ссылкой на голову (Node | None); пустой список — None.
Класс Node — единственный здесь, и у него только __init__ (по заданию).
Все функции, которые могут сменить голову, возвращают новую голову.
"""

class Node:
    """Узел односвязного списка: значение и ссылка на следующий узел."""

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def ll_prepend(head: Node | None, value) -> Node:
    """Добавить узел в начало (за O(1)) и вернуть новую голову."""
    return Node(value, head)


def ll_from_list(values: list) -> Node | None:
    """Собрать связный список из обычного списка с сохранением порядка. O(n)."""
    head = None
    for value in reversed(values):
        head = ll_prepend(head, value)
    return head


def ll_to_list(head: Node | None) -> list:
    """Вернуть значения узлов от головы к хвосту обычным списком. O(n)."""
    values = []
    current = head
    while current is not None:
        values.append(current.value)
        current = current.next
    return values


def ll_length(head: Node | None) -> int:
    """Количество узлов проходом от головы. O(n)."""
    count = 0
    current = head
    while current is not None:
        count += 1
        current = current.next
    return count


def ll_append(head: Node | None, value) -> Node:
    """Добавить элемент в конец (проходом от головы, O(n)) и вернуть голову."""
    new_node = Node(value)
    if head is None:
        return new_node
    current = head
    while current.next is not None:
        current = current.next
    current.next = new_node
    return head


def ll_insert(head: Node | None, idx: int, value) -> Node:
    """Вставить элемент на позицию idx (0 <= idx <= length) и вернуть голову.

    O(1) для idx == 0, до O(n) для остальных позиций.
    При индексе вне диапазона бросает IndexError.
    """
    if idx < 0 or idx > ll_length(head):
        raise IndexError(f"Индекс {idx} вне диапазона для списка длины {ll_length(head)}")
    if idx == 0:
        return ll_prepend(head, value)

    # идём к узлу, который будет стоять перед новым
    current = head
    for _ in range(idx - 1):
        current = current.next

    new_node = Node(value, current.next)
    current.next = new_node
    return head


def ll_remove(head: Node | None, value) -> Node | None:
    """Удалить первое вхождение value и вернуть голову. До O(n).

    Если значения нет — бросает ValueError (как list.remove).
    """
    if head is None:
        raise ValueError(f"Значение не найдено: {value!r}")
    if head.value == value:
        return head.next

    current = head
    while current.next is not None and current.next.value != value:
        current = current.next
    if current.next is None:
        raise ValueError(f"Значение не найдено: {value!r}")

    # перепрыгиваем через ненужный узел
    current.next = current.next.next
    return head


def ll_reverse(head: Node | None) -> Node | None:
    """Развернуть список на месте, меняя ссылки узлов. O(n) времени, O(1) памяти.

    Возвращает новую голову (бывший хвост).
    """
    prev = None
    cur = head
    while cur is not None:
        nxt = cur.next   # запоминаем следующий узел
        cur.next = prev  # разворачиваем ссылку назад
        prev = cur
        cur = nxt
    return prev


def ll_repr(head: Node | None) -> str:
    """Строковое представление: "[1] -> [2] -> [3] -> None"; пустой — "None". O(n)."""
    parts = []
    current = head
    while current is not None:
        parts.append(f"[{current.value}]")
        current = current.next
    parts.append("None")
    return " -> ".join(parts)


def main() -> None:
    """Ручная проверка всех функций — удобно для скриншота."""
    head = ll_from_list([1, 2, 3])
    print("=== ОСНОВНОЕ ===")
    print("from_list([1, 2, 3]):", ll_repr(head))
    print("to_list:", ll_to_list(head), "| length:", ll_length(head))

    head = ll_prepend(head, 0)
    print("prepend 0:", ll_repr(head))
    head = ll_append(head, 4)
    print("append 4:", ll_repr(head))
    head = ll_insert(head, 2, 67)
    print("insert(2, 67):", ll_repr(head))
    head = ll_remove(head, 67)
    print("remove 67:", ll_repr(head))

    print("\n=== ll_reverse ===")
    print("до:   ", ll_repr(head))
    head = ll_reverse(head)
    print("после:", ll_repr(head))

    print("\n=== ОШИБКИ ===")
    try:
        ll_insert(head, 10, 5)
    except IndexError as e:
        print("insert вне диапазона -> IndexError:", e)
    try:
        ll_remove(head, 52)
    except ValueError as e:
        print("remove отсутствующего -> ValueError:", e)
    print("пустой список:", ll_repr(None), "| from_list([]) is None:", ll_from_list([]) is None)


if __name__ == "__main__":
    main()

# python3 -m src.lab10.linked_list
```

| Функция | Что делает | Сложность |
| --- | --- | --- |
| `ll_from_list(values)` | Собирает список из значений в исходном порядке. | `O(n)` |
| `ll_to_list(head)` | Собирает значения в обычный список. | `O(n)` |
| `ll_length(head)` | Считает узлы проходом от головы. | `O(n)` |
| `ll_prepend(head, value)` | Добавляет новый узел перед головой. | `O(1)` |
| `ll_append(head, value)` | Добавляет узел в конец, дойдя до хвоста. | `O(n)` |
| `ll_insert(head, idx, value)` | Вставляет узел по индексу от `0` до длины включительно. Вне диапазона выбрасывает `IndexError`. | `O(1)` для головы, до `O(n)` для остальных позиций |
| `ll_remove(head, value)` | Удаляет первое совпадение. Если значения нет, выбрасывает `ValueError`. | До `O(n)` |
| `ll_reverse(head)` | Разворачивает список на месте, меняя ссылки существующих узлов. | `O(n)` по времени, `O(1)` доп. памяти |
| `ll_repr(head)` | Возвращает строку со значениями и ссылками. Для пустого списка возвращает строку `"None"`. | `O(n)` для значений с представлением фиксированной длины |

![фото](../../images/lab10/image2.png)
`ll_repr` печатает цепочку узлов в виде `[значение] -> ... -> None`, а `ll_reverse` разворачивает её на месте: три ссылки `prev / cur / nxt` переставляют `next` каждого узла назад за `O(n)` времени и `O(1)` доп. памяти.

## ⏰ src/lab10/bench.py (bench = benchmark, «замер/бенчмарк» — файл с замерами производительности)

``` python
"""
Замеры через timeit на n = 10_000 и 100_000; результат — таблицей в консоль
и в data/lab10/bench.csv.
"""

import timeit
from collections import deque
from pathlib import Path

from src.lab04.io_txt_csv import ensure_parent_dir, write_csv
from src.lab10.linked_list import ll_prepend

SIZES = (10_000, 100_000)
OUT_CSV = Path(__file__).resolve().parents[2] / "data" / "lab10" / "bench.csv"
HEADER = ("operation", "n", "list_seconds", "deque_or_ll_seconds", "speedup")


def bench_queue(n: int) -> tuple[float, float]:
    """Измерить n удалений из начала list и deque."""
    values = list(range(n))
    q = deque(range(n))
    t_list = timeit.timeit(lambda: values.pop(0), number=n)
    t_deque = timeit.timeit(lambda: q.popleft(), number=n)
    return t_list, t_deque


def bench_prepend(n: int) -> tuple[float, float]:
    """Измерить n вставок в начало list и связного списка."""
    t_list = timeit.timeit(
        "values.insert(0, 1)",
        setup="values = []",
        number=n,
    )
    t_ll = timeit.timeit(
        "head = ll_prepend(head, 1)",
        setup="head = None",
        number=n,
        globals={"ll_prepend": ll_prepend},
    )
    return t_list, t_ll


def print_table(rows: list[tuple]) -> None:
    """Напечатать таблицу времени и ускорения."""
    print(f"{'operation':<12} {'n':>8} {'list, c':>12} {'deque/ll, c':>14} {'раз':>10}")
    print("-" * 60)
    for operation, n, t_list, t_other, speedup in rows:
        print(f"{operation:<12} {n:>8} {t_list:>12} {t_other:>14} {speedup:>10}")


def main() -> None:
    """Сравнить структуры и сохранить CSV."""
    rows = []
    for n in SIZES:
        for operation, fn in (("queue", bench_queue), ("prepend", bench_prepend)):
            t_list, t_other = fn(n)
            rows.append((
                operation,
                n,
                f"{t_list:.6f}",
                f"{t_other:.6f}",
                f"{t_list / t_other:.2f}",
            ))
    print_table(rows)
    ensure_parent_dir(str(OUT_CSV))
    write_csv(rows, str(OUT_CSV), header=HEADER)
    print("\nСохранено:", OUT_CSV)


if __name__ == "__main__":
    main()

# python3 -m src.lab10.bench
```
![фото](../../images/lab10/image3.png)

Результат в `data/lab10/bench.csv`

[Таблица замеров CSV](/data/lab10/bench.csv)

### Выводы по бенчмаркам

**Очередь: `deque` быстрее `list`.** На `100 000` удалений `list.pop(0)` оказался примерно в `249.06` раз медленнее `deque.popleft()`. Причина в том, что `list` — это непрерывный массив, и удаление первого элемента сдвигает все оставшиеся `n-1` элементов влево (`O(n)` на операцию, `O(n²)` на серию). `deque` устроен как двусвязный список блоков: `popleft()` просто отцепляет левый край за `O(1)`, поэтому серия из `n` удалений занимает `O(n)`.

**Вставка в начало: `ll_prepend` быстрее `list.insert(0, x)`.** На `100 000` вставок `list.insert(0, x)` оказался примерно в `128.01` раз медленнее `ll_prepend`. `list.insert(0, x)` сдвигает все уже добавленные элементы (`O(n)` на операцию, `O(n²)` на серию). `ll_prepend` создаёт новый узел со ссылкой на прежнюю голову за `O(1)` независимо от длины списка, поэтому серия из `n` вставок занимает `O(n)`. При росте `n` с `10 000` до `100 000` время `ll_prepend` выросло примерно в `11.5` раза — линейно, а не квадратично.
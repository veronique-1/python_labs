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
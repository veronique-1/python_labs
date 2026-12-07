from collections import deque


# ============ СТЕК ============

def stack_push(st: list, item) -> None:
    """Добавить элемент на вершину стека (O(1))."""
    st.append(item)


def stack_pop(st: list):
    """Снять верхний элемент стека. IndexError, если пусто."""
    if not st:
        raise IndexError('Нельзя снять элемент с пустого стека')
    return st.pop()


def stack_peek(st: list):
    """Вернуть верхний элемент без удаления (None, если пусто)."""
    return st[-1] if st else None


def stack_is_empty(st: list) -> bool:
    """Проверить, пуст ли стек."""
    return not st


# ============ ОЧЕРЕДЬ ============

def queue_enqueue(q: deque, item) -> None:
    """Добавить элемент в конец очереди (O(1))."""
    q.append(item)


def queue_dequeue(q: deque):
    """Снять первый элемент очереди. IndexError, если пусто."""
    if not q:
        raise IndexError('Нельзя снять элемент с пустой очереди')
    return q.popleft()


def queue_peek(q: deque):
    """Вернуть первый элемент без удаления (None, если пусто)."""
    return q[0] if q else None


def queue_is_empty(q: deque) -> bool:
    """Проверить, пуста ли очередь."""
    return not q


# ============ ПРОВЕРКА СКОБОК ============

def is_balanced(s: str) -> bool:
    """Проверить правильность скобочной последовательности (O(n))."""
    st = []
    pairs = {')': '(', ']': '[', '}': '{'}

    for char in s:
        if char in '([{':
            stack_push(st, char)
        elif char in pairs:
            # Если стек пуст или на вершине не та скобка — ошибка
            if stack_is_empty(st) or stack_pop(st) != pairs[char]:
                return False

    # Если после прохода стек не пуст — остались незакрытые скобки
    return stack_is_empty(st)


# ============ ТЕСТИРОВАНИЕ ============

def main() -> None:
    """Демонстрация работы структур."""
    print("=== СТЕК ===")
    st = []
    print('Стек пуст:', stack_is_empty(st))
    stack_push(st, 69)
    stack_push(st, 3)
    stack_push(st, 77)
    print('Стек:', st)
    print('Вершина:', stack_peek(st))
    print('Сняли:', stack_pop(st))
    print('После снятия:', st)

    print("\n=== ОЧЕРЕДЬ ===")
    q = deque()
    print('Очередь пуста:', queue_is_empty(q))
    queue_enqueue(q, 911)
    queue_enqueue(q, 52)
    queue_enqueue(q, 67)
    print('Очередь:', list(q))
    print('Первый:', queue_peek(q))
    print('Сняли:', queue_dequeue(q))
    print('После снятия:', list(q))

    print("\n=== ПРОВЕРКА СКОБОК ===")
    for text in ('([]{})', '([)]', '((', '', 'x + [a * (b + c)]'):
        print(f'{text!r}: {is_balanced(text)}')


if __name__ == '__main__':
    main()
from src.lab09.group import ensure_storage, add_student

path = 'data/lab09/students0.csv'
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
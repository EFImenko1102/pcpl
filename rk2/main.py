# используется для сортировки
from operator import itemgetter


class Column:
    def __init__(self, id, name, size, table_id):
        self.id = id
        self.name = name
        self.size = size
        self.table_id = table_id


class Table:
    def __init__(self, id, name):
        self.id = id
        self.name = name


class TableColumn:
    def __init__(self, table_id, column_id):
        self.table_id = table_id
        self.column_id = column_id


# Таблицы данных
tables = [
    Table(1, 'Пользователи'),
    Table(2, 'Заказы'),
    Table(3, 'Товары'),
    Table(4, 'Аналитика'),
    Table(5, 'Логи'),
]

# Колонки данных
columns = [
    Column(1, 'Счетчик просмотров', 8, 4),
    Column(2, 'Количество заказов', 4, 1),
    Column(3, 'Набор тегов', 64, 3),
    Column(4, 'Список файлов', 128, 5),
    Column(5, 'Идентификатор', 8, 1),
    Column(6, 'Электронная почта', 64, 1),
    Column(7, 'Стоимость', 8, 2),
    Column(8, 'Дата создания', 8, 2),
]

# Связь многие-ко-многим
tables_columns = [
    TableColumn(1, 2),
    TableColumn(1, 3),
    TableColumn(1, 5),
    TableColumn(1, 6),
    TableColumn(1, 8),
    TableColumn(2, 2),
    TableColumn(2, 4),
    TableColumn(2, 5),
    TableColumn(2, 7),
    TableColumn(2, 8),
    TableColumn(3, 1),
    TableColumn(3, 3),
    TableColumn(3, 5),
    TableColumn(3, 7),
    TableColumn(3, 8),
    TableColumn(4, 1),
    TableColumn(4, 5),
    TableColumn(4, 8),
    TableColumn(5, 1),
    TableColumn(5, 4),
    TableColumn(5, 5),
    TableColumn(5, 8),
]


def task_b1(tables, columns):
    """Связанные колонки и таблицы в порядке названий колонок."""
    rows = [
        (c.name, c.size, t.name)
        for t in tables
        for c in columns
        if c.table_id == t.id
    ]
    return sorted(rows, key=itemgetter(0))


def task_b2(tables, columns):
    """Таблицы с колонками в порядке убывания их количества."""
    counts = []
    for table in tables:
        count = sum(1 for c in columns if c.table_id == table.id)
        if count:
            counts.append((table.name, count))
    return sorted(counts, key=itemgetter(1), reverse=True)


def task_b3(tables, columns, tables_columns):
    """Таблицы для каждой колонки с названием на «ов» по связи M:N."""
    result = {}
    for column in columns:
        if column.name.endswith('ов'):
            result[column.name] = [
                t.name
                for t in tables
                for link in tables_columns
                if link.table_id == t.id and link.column_id == column.id
            ]
    return result


def main():
    print('Задание Б1')
    print(task_b1(tables, columns))
    print('\nЗадание Б2')
    print(task_b2(tables, columns))
    print('\nЗадание Б3')
    print(task_b3(tables, columns, tables_columns))


if __name__ == '__main__':
    main()

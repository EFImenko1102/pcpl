import unittest

if __package__:
    from .main import Column, Table, TableColumn, task_b1, task_b2, task_b3
else:
    from main import Column, Table, TableColumn, task_b1, task_b2, task_b3


class TestQueries(unittest.TestCase):
    def setUp(self):
        self.tables = [Table(10, 'Заказы'), Table(20, 'Товары')]
        self.columns = [
            Column(1, 'Стоимость', 8, 10),
            Column(2, 'Набор тегов', 64, 20),
            Column(3, 'Код', 4, 20),
        ]

    def test_b1_sort_by_column_name(self):
        result = task_b1(self.tables, self.columns)
        self.assertEqual(result, [
            ('Код', 4, 'Товары'),
            ('Набор тегов', 64, 'Товары'),
            ('Стоимость', 8, 'Заказы'),
        ])

    def test_b2_sort_by_column_count_descending(self):
        result = task_b2(self.tables, self.columns)
        self.assertEqual(result, [('Товары', 2), ('Заказы', 1)])

    def test_b3_suffix_and_many_to_many(self):
        links = [TableColumn(10, 1), TableColumn(10, 2), TableColumn(20, 2)]
        result = task_b3(self.tables, self.columns, links)
        self.assertEqual(result, {'Набор тегов': ['Заказы', 'Товары']})


if __name__ == '__main__':
    unittest.main()

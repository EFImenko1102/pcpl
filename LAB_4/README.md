# Лабораторная работа №4. Заказ кофе

[Задание](https://github.com/ugapanyuk/BKIT_2021/wiki/lab_python_test)

## Запуск из корня проекта в PowerShell

```powershell
.\.venv\Scripts\python.exe -m pip install -r LAB_4/requirements.txt
.\.venv\Scripts\python.exe LAB_4/main.py
.\.venv\Scripts\python.exe -m unittest discover -s LAB_4 -v
.\.venv\Scripts\python.exe -m behave LAB_4/features --no-color
```

## Как устроен заказ

| Шаблон | Где реализован | Что меняется |
| --- | --- | --- |
| Фабричный метод | CoffeeBar.create_drink | Подкласс выбирает базовый напиток. |
| Декоратор | Milk, Syrup | Каждая добавка оборачивает напиток, дополняет название и увеличивает цену. |
| Стратегия | regular, student | В order передаётся функция расчёта итоговой цены. |

Эспрессо стоит 120 рублей. Молоко добавляет 30 рублей, сироп — 20. Студент платит 90 % от 170 рублей, то есть 153 рубля. Цены хранятся в целых рублях.

## Проверки

- В test_coffee.py шесть тестов unittest. Mock проверяет однократную печать чека и передачу цены с добавками в стратегию.
- В features/coffee.feature три сценария на русском языке. Функции в features/steps/coffee_steps.py связывают их шаги с кодом программы.

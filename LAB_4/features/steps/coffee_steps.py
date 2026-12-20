import sys
from pathlib import Path

from behave import given, when, then

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from main import EspressoBar, LatteBar, Milk, Syrup, regular, student, print_receipt

@given("я заказываю {drink}")
def choose(context, drink):
    bars = {"латте": LatteBar, "эспрессо": EspressoBar}
    context.bar = bars[drink]()
    context.extras = []


@given("добавляю {extra}")
def add(context, extra):
    extras = {"молоко": Milk, "сироп": Syrup}
    context.extras.append(extras[extra])


@when("я оплачиваю заказ {mode}")
def pay(context, mode):
    rates = {"без скидки": regular, "со студенческой скидкой": student}
    context.total = context.bar.order(context.extras, rates[mode], print_receipt)


@then("к оплате {amount:d} рублей")
@then("к оплате {amount:d} рубля")
def check_total(context, amount):
    assert context.total == amount, f"Ожидалось {amount}, получено {context.total}"



from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True)
class Drink:
    name: str
    price: int


# Декоратор сохраняет интерфейс напитка и дополняет его.
class AddOn:
    label = ""
    cost = 0

    def __init__(self, drink):
        self.drink = drink

    @property
    def name(self):
        return f"{self.drink.name} + {self.label}"

    @property
    def price(self):
        return self.drink.price + self.cost


class Milk(AddOn):
    label = "молоко"
    cost = 30


class Syrup(AddOn):
    label = "сироп"
    cost = 20


# Стратегии расчёта цены в целых рублях.
def regular(price):
    return price


def student(price):
    return price * 90 // 100


class CoffeeBar(ABC):
    @abstractmethod
    def create_drink(self):
        """Фабричный метод определяет базовый напиток."""

    def order(self, extras, pricing, receipt):
        drink = self.create_drink()
        for extra in extras:
            drink = extra(drink)
        total = pricing(drink.price)
        receipt(drink.name, total)
        return total


class EspressoBar(CoffeeBar):
    def create_drink(self):
        return Drink("Эспрессо", 120)


class LatteBar(CoffeeBar):
    def create_drink(self):
        return Drink("Латте", 180)


def print_receipt(name, total):
    print(f"{name} — к оплате {total} руб.")


if __name__ == "__main__":
    print("Обычная цена")
    LatteBar().order([], regular, print_receipt)
    LatteBar().order([Syrup], regular, print_receipt)
    print("Студенческая скидка 10 %")
    EspressoBar().order([Milk, Syrup], student, print_receipt)

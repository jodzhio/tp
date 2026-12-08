from abc import ABC, abstractmethod

class Attacker(ABC):
    @abstractmethod
    def attack(self, unit: "Unit") -> None:
        pass

class Moveable(ABC):
    @abstractmethod
    def move(self, x: int, y: int) -> None:
        pass

class GameObject:
    def __init__(self, id: int, name: str, x: int, y: int):
        self._id = id
        self._name = name
        self._x = x
        self._y = y

    def get_id(self) -> int:
        return self._id

    def get_name(self) -> str:
        return self._name

    def get_x(self) -> int:
        return self._x

    def get_y(self) -> int:
        return self._y

class Unit(GameObject):
    def __init__(self, id: int, name: str, x: int, y: int, hp: float):
        if hp <= 0:
            raise ValueError("Начальное здоровье должно быть положительным")
        super().__init__(id, name, x, y)
        self._hp = hp

    def is_alive(self) -> bool:
        return self._hp > 0

    def get_hp(self) -> float:
        return self._hp

    def receive_damage(self, damage: float) -> None:
        if damage < 0:
            raise ValueError("Урон не может быть отрицательным")
        self._hp = max(0, self._hp - damage)

class Building(GameObject):
    def __init__(self, id: int, name: str, x: int, y: int, built: bool = False):
        super().__init__(id, name, x, y)
        self._built = built

    def is_built(self) -> bool:
        return self._built

class Archer(Unit, Attacker, Moveable):
    def attack(self, unit: Unit) -> None:
        if not self.is_alive():
            raise ValueError("Мёртвый лучник не может атаковать")
        unit.receive_damage(10)

    def move(self, x: int, y: int) -> None:
        if not self.is_alive():
            raise ValueError("Мёртвый лучник не может двигаться")
        self._x = x
        self._y = y

class Fort(Building, Attacker):
    def attack(self, unit: Unit) -> None:
        if not self.is_built():
            raise ValueError("Недостроенная крепость не может атаковать")
        unit.receive_damage(20)

class MobileHouse(Building, Moveable):
    def move(self, x: int, y: int) -> None:
        self._x = x
        self._y = y

archer = Archer(1, "Лучник", 0, 0, 30)
enemy = Unit(2, "Противник", 2, 0, 25)
fort = Fort(3, "Крепость", 0, 1, built=True)
house = MobileHouse(4, "Дом на колёсах", 1, 1)

archer.move(1, 0)
archer.attack(enemy)
fort.attack(enemy)
house.move(2, 1)

assert (archer.get_x(), archer.get_y()) == (1, 0)
assert enemy.get_hp() == 0
assert not enemy.is_alive()
assert (house.get_x(), house.get_y()) == (2, 1)

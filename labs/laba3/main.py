from abc import ABC, abstractmethod
from dataclasses import dataclass

class Settings:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            obj = super().__new__(cls)
            obj.theme = "light"
            cls._instance = obj
        return cls._instance

class Logger(ABC):
    @abstractmethod
    def log(self, message: str) -> None:
        pass

class ConsoleLogger(Logger):
    def log(self, message: str) -> None:
        print(message)

class MemoryLogger(Logger):
    def __init__(self):
        self.messages = []

    def log(self, message: str) -> None:
        self.messages.append(message)

class LoggerCreator(ABC):
    @abstractmethod
    def create_logger(self) -> Logger:
        pass

    def log_message(self, message: str) -> None:
        self.create_logger().log(message)

class ConsoleCreator(LoggerCreator):
    def create_logger(self) -> Logger:
        return ConsoleLogger()

class MemoryCreator(LoggerCreator):
    def __init__(self):
        self.logger = MemoryLogger()

    def create_logger(self) -> Logger:
        return self.logger

class Button(ABC):
    @abstractmethod
    def paint(self) -> str:
        pass

class Checkbox(ABC):
    @abstractmethod
    def paint(self) -> str:
        pass

class LightButton(Button):
    def paint(self) -> str:
        return "Светлая кнопка"

class LightCheckbox(Checkbox):
    def paint(self) -> str:
        return "Светлый флажок"

class DarkButton(Button):
    def paint(self) -> str:
        return "Тёмная кнопка"

class DarkCheckbox(Checkbox):
    def paint(self) -> str:
        return "Тёмный флажок"

class ThemeFactory(ABC):
    @abstractmethod
    def create_button(self) -> Button:
        pass

    @abstractmethod
    def create_checkbox(self) -> Checkbox:
        pass

class LightFactory(ThemeFactory):
    def create_button(self) -> Button:
        return LightButton()

    def create_checkbox(self) -> Checkbox:
        return LightCheckbox()

class DarkFactory(ThemeFactory):
    def create_button(self) -> Button:
        return DarkButton()

    def create_checkbox(self) -> Checkbox:
        return DarkCheckbox()

class Application:
    def __init__(self, factory: ThemeFactory):
        self.button = factory.create_button()
        self.checkbox = factory.create_checkbox()

    def paint(self) -> tuple[str, str]:
        return self.button.paint(), self.checkbox.paint()

@dataclass(frozen=True)
class Pizza:
    dough: str
    sauce: str
    toppings: tuple[str, ...]

class PizzaBuilder:
    def __init__(self, dough: str, sauce: str):
        self.dough = dough
        self.sauce = sauce
        self.toppings: list[str] = []

    def add_topping(self, topping: str):
        self.toppings.append(topping)
        return self

    def build(self) -> Pizza:
        return Pizza(self.dough, self.sauce, tuple(self.toppings))

# Singleton: повторное обращение возвращает тот же объект с тем же состоянием.
settings = Settings()
settings.theme = "dark"
assert Settings() is settings
assert Settings().theme == "dark"

# Factory Method: общий сценарий не зависит от способа записи сообщения.
memory = MemoryCreator()
memory.log_message("Первое сообщение")
memory.log_message("Второе сообщение")
assert memory.logger.messages == ["Первое сообщение", "Второе сообщение"]
ConsoleCreator().log_message("Сообщение в консоль")

# Abstract Factory: кнопка и флажок создаются из одной темы.
assert Application(LightFactory()).paint() == (
    "Светлая кнопка", "Светлый флажок"
)
assert Application(DarkFactory()).paint() == (
    "Тёмная кнопка", "Тёмный флажок"
)

# Builder: после сборки первой пиццы её состав больше не меняется.
builder = PizzaBuilder("тонкое", "томатный")
first = builder.add_topping("сыр").build()
second = builder.add_topping("грибы").build()
assert first.toppings == ("сыр",)
assert second.toppings == ("сыр", "грибы")

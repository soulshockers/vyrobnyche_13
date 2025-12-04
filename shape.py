import turtle
from abc import ABC, abstractmethod


class Shape(ABC):
    def __init__(self, t: turtle.Turtle, x: int = 0, y: int = 0):
        self.t = t
        self.x = x
        self.y = y

    def move_to_start(self):
        self.t.penup()
        self.t.goto(self.x, self.y)
        self.t.pendown()

    @abstractmethod
    def draw(self):
        pass

    @staticmethod
    def info():
        return "Це базовий клас усіх фігур"

    @classmethod
    def description(cls):
        return f"Це клас: {cls.__name__}"

    @classmethod
    def from_string(cls, t: turtle.Turtle, string: str):
        parts = [int(p) for p in string.split(',')]

        # Припускаємо перші два як x, y, інші як додаткові параметри
        x, y = parts[0], parts[1] if len(parts) > 1 else 0
        other_params = parts[2:] if len(parts) > 2 else []
        return cls(t, x, y, *other_params)

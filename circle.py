import turtle

from shape import Shape


class Circle(Shape):
    def __init__(self, t: turtle.Turtle, x: int = 0, y: int = 0, radius: int = 150):
        super().__init__(t, x, y)
        self.radius = radius

    def draw(self):
        self.move_to_start()
        self.t.circle(self.radius)

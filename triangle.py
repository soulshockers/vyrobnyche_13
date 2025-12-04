import turtle

from shape import Shape



class Triangle(Shape):
    def __init__(self, t: turtle.Turtle, x: int, y: int, size: int = 100):
        super().__init__(t, x, y)
        self.size = size

    def draw(self):
        self.move_to_start()
        for _ in range(3):
            self.t.forward(self.size)
            self.t.left(120)

import turtle

from shape import Shape



class Snowflake(Shape):
    def __init__(self, t: turtle.Turtle, x: int, y: int, rays: int = 8, length: int = 80):
        super().__init__(t, x, y)
        self.rays = rays
        self.length = length

    def draw(self):
        self.move_to_start()
        for _ in range(self.rays):
            self.t.forward(self.length)
            self.t.backward(self.length)
            self.t.right(360 / self.rays)

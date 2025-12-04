import turtle

from shape import Shape



class Sun(Shape):
    def __init__(self, t: turtle.Turtle, x: int, y: int, rays: int = 36, length: int = 120):
        super().__init__(t, x, y)
        self.rays = rays
        self.length = length

    def draw(self):
        self.move_to_start()
        for _ in range(self.rays):
            self.t.forward(self.length)
            self.t.backward(self.length)
            self.t.right(360 / self.rays)

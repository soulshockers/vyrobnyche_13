import turtle

from circle import Circle
from snowflake import Snowflake
from square import Square
from star import Star
from sun import Sun
from triangle import Triangle

# --- Демо ---
if __name__ == "__main__":
    screen = turtle.Screen()
    screen.title("My Turtle App")
    screen.bgcolor("lightblue")
    screen = turtle.Screen()
    canvas = screen.getcanvas()
    root = canvas.winfo_toplevel()

    # Увімкнути fullscreen
    root.attributes("-fullscreen", True)


    # Вийти з fullscreen по Escape
    def exit_fullscreen(event):
        root.attributes("-fullscreen", False)

    root.bind("<Escape>", exit_fullscreen)

    t = turtle.Turtle()
    t.speed(0)

    square = Square(t, x=0, y=0, size=120)
    star = Star(t, x=-200, y=150, size=180)
    sun = Sun(t, x=200, y=-100)
    snowflake = Snowflake(t, x=-200, y=-150, length=100)
    circle = Circle(t, x=0, y=0, radius=30)
    triangle = Triangle(t, x=-400, y=-400, size=100)

    square.draw()
    star.draw()
    sun.draw()
    snowflake.draw()
    circle.draw()
    triangle.draw()

    turtle.done()
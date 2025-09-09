import turtle

class Ball(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.speed(0)
        self.shape("square")
        self.color("black")
        self.penup()
        self.goto(0, 0)
        self.dx = 0.2
        self.dy = 0.2
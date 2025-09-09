import turtle

class Paddle(turtle.Turtle):
    def __init__(self, x, color): 
        super().__init__()
        self.speed(0) #set the speed of animation
        self.shape("square") #set the shape of the object
        self.color(color) #set the color of the shape
        self.shapesize(stretch_wid=5, stretch_len=1) #set the shapesize of the object
        self.penup() #no drawing when moving
        self.goto(x, 0) #set the position of the object

    def paddle_up(self): 
        y = self.ycor() #get the y coordinate of the paddle
        y += 20 #set the y to increase be 20
        self.sety(y) #set the new y coordinate

    def paddle_down(self):
        y = self.ycor() #get the y coordinate of the paddle
        y -= 20 #set the y to decrease be 20
        self.sety(y) #set the new y coordinate
#import turtle module
import turtle

#intialize screen
window = turtle.Screen()
#set the title of the window
window.title("Ping Pong")
#set the background color of the window
window.bgcolor("white")
#set the width & height of the window
window.setup(width=1000, height=800)
#stops the window from updating automatically
window.tracer(0)

#paddle1
from paddle import Paddle
paddle1 = Paddle(-470, "gray")

#paddle2
paddle2 = Paddle(470, "red")

#ball
from ball import Ball
ball = Ball()

#kayboard bindings
window.listen() #tell the window to expect keyboard input
window.onkeypress(paddle1.paddle_up, "w") #when press "w" the function paddle1_up is invoked
window.onkeypress(paddle1.paddle_down, "s") #when press "s" the function paddle1_down is invoked
window.onkeypress(paddle2.paddle_up, "Up") #when press "up arow" the function paddle2_up is invoked
window.onkeypress(paddle2.paddle_down, "Down") #when press "down arow" the function paddle2_down is invoked

#main game loop
while True:
    #updates the screen everytime the loop run
    window.update()
    #move the ball
    ball.setx(ball.xcor() + ball.dx) #everytime loops run the position of ball +0.1 on xaxis
    ball.sety(ball.ycor() + ball.dy) #everytime loops run the position of ball +0.1 0n yaxis

    #border check, top border +400px, bottom border -400px, right border +500px, left border -500px, ball is 20px
    if ball.ycor() > 390: #if ball is at top border
        ball.sety(390) #set y coordinate at +390
        ball.dy *= -1 #reverse direction, making dy -1

    if ball.ycor() < -390: #if ball is at bottom border
        ball.sety(-390) #set y coordinate at -390
        ball.dy *= -1 #reverse direction, making dy -1

    if ball.xcor() > 490: #if ball at over right border
        ball.goto(0, 0) #set y, x coordinate at 0,0
        ball.dx *= -1 #reverse direction, making dx -1

    if ball.xcor() < -490: #if ball at over left border
        ball.goto(0, 0) #set y,x coordinate at 0,0
        ball.dx *= -1 #reverse direction, making dx -1

    #ball & paddle1 collision
    if (ball.xcor() < -460 and ball.xcor() > -470) and (ball.ycor() < paddle1.ycor() + 40 and ball.ycor() > paddle1.ycor() - 40):
        ball.setx(-460)
        ball.dx *= -1
    
    #ball & paddle2 collision
    if (ball.xcor() > 460 and ball.xcor() < 470) and (ball.ycor() < paddle2.ycor() + 40 and ball.ycor() > paddle2.ycor() - 40):
        ball.setx(460)
        ball.dx *= -1
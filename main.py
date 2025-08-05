from turtle import *
from paddle import Paddle
from ball import Ball
import time
from scoreboard import Scoreboard

Font = ("Arial", 24, "bold")

screen = Screen()
screen.setup(800, 600)
screen.bgcolor("black")
screen.title("PONG_GAME")
screen.tracer(0) # Turning animation off


r_paddle = Paddle((350, 0 )) # Right paddle object created at the position 350, 0.
l_paddle = Paddle((-350, 0)) # Left Paddle object created at the position -350, 0.

ball = Ball()



screen.listen()

screen.onkey(r_paddle.go_up, "Up") # Right player up movement using UP key.
screen.onkey(r_paddle.go_down, "Down")# Right player down movement using DOWN key.

screen.onkey(l_paddle.go_up, "w") # Left player up-down movement using W and S key.
screen.onkey(l_paddle.go_down, "s")

l_position = (-100, 260) # Position of the left player score.
l_scoreboard = Scoreboard(l_position)

r_position = (100, 260) # position of the right player score.
r_scoreboard = Scoreboard(r_position)



l_score = 0
r_score = 0

game_is_on = True  # by setting tracer to zero. we turn animation OFF; then by updating the screen, all objects will reappear.
while game_is_on:
    time.sleep(0.1)
    screen.update() # after turning animation off. using update to
    ball.move()

    #Detecting the wall collision.
    if ball.ycor() > 280 or ball.ycor() < -280 :
        ball.bounce()

    #Detect collision with the both paddles.
    if (ball.distance(r_paddle) < 50 and ball.xcor() > 320) or (ball.distance(l_paddle) < 50 and ball.xcor() < -320): #
        ball.bounce_x()

    if ball.xcor() > 390: # Left player scores.
        ball.goto(0, 0)
        time.sleep(0.2) # Adding small delay for resetting the game.
        ball.move()
        l_scoreboard.increase_score()
        continue

    if ball.xcor() < -390: # Right player score.
        ball.goto(0, 0) # Resetting the ball position.
        time.sleep(0.2)
        ball.move() # Ball moves to random direction.
        r_scoreboard.increase_score()
        continue





screen.exitonclick()
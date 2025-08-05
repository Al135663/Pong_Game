from turtle import Turtle
import random
X = [-10, 10]
Y = [-10, 10]

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("white")
        self.penup()
        self.x_move = random.choice(X)
        self.y_move = random.choice(Y)


    def move(self):
        new_y = self.ycor() + self.y_move
        new_x = self.xcor() + self.x_move
        self.goto(new_x, new_y)


    def bounce(self):
        self.y_move *= -1


    def bounce_x(self):
        self.x_move *= -1



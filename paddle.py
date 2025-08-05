from turtle import *

class Paddle(Turtle):
    def __init__(self, position):
        super().__init__()
        self.shape("square")
        self.penup()
        self.color("white")
        self.shapesize(5, 1)
        self.goto(position)


    def go_up(self):
        if self.ycor() < 240: # limit the paddle movement, so paddles does not go out of screen.
            self.sety(self.ycor() + 20)

    def go_down(self):
        if self.ycor() > -240: # limit the paddle movement
            y = self.ycor()
            self.sety(y - 20)

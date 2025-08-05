from turtle import Turtle

FONT = ("Arial", 15, "bold")

class Scoreboard(Turtle):
    def __init__(self, position):
        super().__init__()
        self.score = 0
        self.color("blue")
        self.hideturtle()
        self.penup()
        self.goto(position)
        self.refresh()

    def refresh(self):
        self.clear()
        self.write(f"Score: {self.score}", align="center", font= FONT)

    def increase_score(self):
        self.score += 1
        self.refresh()
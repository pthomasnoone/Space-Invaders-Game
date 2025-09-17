from turtle import Turtle

class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.color("white")
        self.hideturtle()
        self.penup()
        self.score = 0
        self.goto(-250, 285)
        self.write(f"Score: {self.score}", align="center", font=("Courier New", 44, "normal"))

    def update_scoreboard(self):
        self.clear()
        self.goto(-250, 285)
        self.score += 1
        self.write(f"Score: {self.score}", align="center", font=("Courier New", 44, "normal"))

    def victory(self):
        self.clear()
        self.goto(0, 0)
        self.write(f"You Win! Final Score: {self.score}", align="center", font=("New Courier", 36, "normal"))

    def defeat(self):
        self.clear()
        self.goto(0, 0)
        self.write(f"You Lose! Final Score: {self.score}", align="center", font=("New Courier", 36, "normal"))

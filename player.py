from turtle import Turtle

class Player(Turtle):

    def __init__(self):
        super().__init__()
        self.shape("square")
        self.color("green")
        self.shapesize(stretch_wid=2, stretch_len=3)
        self.penup()
        self.goto((0, -320))

    def go_left(self):
        new_x = self.xcor() - 40
        self.goto(new_x, self.ycor())
        if self.xcor() < -450:
            self.setx(-450)

    def go_right(self):
        new_x = self.xcor() + 40
        self.goto(new_x, self.ycor())
        if self.xcor() > 450:
            self.setx(450)




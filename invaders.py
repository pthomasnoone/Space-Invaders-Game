from turtle import Turtle

x_coordinates = [-425, -366, -308, -249, -191, -133, -74, -16, 43, 100]
y_coordinates = [275, 225, 175]

class Invaders:

    def __init__(self):
        self.all_invaders = []
        self.direction = 1

    def create_invaders(self):
        for y in y_coordinates:
            for x in x_coordinates:
                new_invader = Turtle("square")
                new_invader.color("gray")
                new_invader.shapesize(stretch_wid=1, stretch_len=2)
                new_invader.penup()
                new_invader.goto(x, y)
                self.all_invaders.append(new_invader)

    def move(self):
        for invader in self.all_invaders:
            invader.setx(invader.xcor() + 5 * self.direction)

        hit_edge = any(inv.xcor() > 450 and self.direction == 1 or inv.xcor() < -450 and self.direction == -1 for inv in self.all_invaders)
        if hit_edge:
            self.direction *= -1
from turtle import Turtle

class PlayerProjectiles:

    def __init__(self):
        self.all_projectiles = []
        self.proj_speed = 7

    def create_projectile(self, x, y):
        new_projectile = Turtle("circle")
        new_projectile.color("white")
        new_projectile.penup()
        new_projectile.goto(x, y)
        self.all_projectiles.append(new_projectile)

    def move(self):
        for proj in self.all_projectiles:
            proj.sety(proj.ycor() + self.proj_speed)







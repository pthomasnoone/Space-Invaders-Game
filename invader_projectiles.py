from turtle import Turtle
import random

class InvaderProjectiles:

    def __init__(self, invaders):
        self.all_projectiles = []
        self.invaders = invaders
        self.proj_speed = 10

    def create_projectiles(self):
        # Random chance to fire each tick
        if random.randint(1, 30) == 1:
            for shot in range(random.randint(1, 6)):
                # Makes sure there are still invaders
                if self.invaders.all_invaders:
                    invader = random.choice(self.invaders.all_invaders)
                    new_projectile = Turtle("circle")
                    new_projectile.color("red")
                    new_projectile.penup()
                    new_projectile.goto(invader.xcor(), invader.ycor() - 5)

                    self.all_projectiles.append(new_projectile)

    def move(self):
        for proj in self.all_projectiles:
            proj.sety(proj.ycor() - self.proj_speed)



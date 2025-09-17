from turtle import Screen
from player import Player
from player_projectiles import PlayerProjectiles
from invaders import Invaders
from invader_projectiles import InvaderProjectiles
from scoreboard import Scoreboard
import time

screen = Screen()
screen.bgcolor("black")
screen.title("Space Invaders")
screen.setup(width=900, height=700)
screen.tracer(0)

player = Player()
player_projectiles = PlayerProjectiles()
invaders = Invaders()
invaders.create_invaders()
invader_projectiles = InvaderProjectiles(invaders)
scoreboard = Scoreboard()

last_shot = 0
cooldown = 0.5

def player_fire():
    global last_shot
    now = time.time()
    if now - last_shot >= cooldown:
        last_shot = now
        player_projectiles.create_projectile(player.xcor(), player.ycor() + 10)


screen.listen()
screen.onkey(player.go_left, "Left")
screen.onkey(player.go_right, "Right")
screen.onkey(player_fire,"space")

game_is_on = True

def game_loop():
    global game_is_on
    if game_is_on:
        screen.update()
        player_projectiles.move()
        invaders.move()
        invader_projectiles.create_projectiles()
        invader_projectiles.move()

        # Game ends in victory if all the invaders are gone
        if not invaders.all_invaders:
            scoreboard.victory()

        for proj in player_projectiles.all_projectiles:
            # Gets rid of projectiles that missed
            if proj.ycor() > 500:
                # Hides the projectile
                proj.hideturtle()
                # Removes the projectile
                player_projectiles.all_projectiles.remove(proj)

        for proj in invader_projectiles.all_projectiles:
            # Gets rid of projectiles that missed
            if proj.ycor() < -500:
                # Hides the projectile
                proj.hideturtle()
                # Removes the projectile
                invader_projectiles.all_projectiles.remove(proj)


        for invader in invaders.all_invaders:
            invader_left = invader.xcor() - 20
            invader_right = invader.xcor() + 20
            invader_top = invader.ycor() + 10
            invader_bottom = invader.ycor() - 10
            for proj in player_projectiles.all_projectiles:
                if invader_left < proj.xcor() < invader_right and invader_bottom < proj.ycor() < invader_top:
                    # Hides the invader
                    invader.hideturtle()
                    # Removes the invader
                    invaders.all_invaders.remove(invader)
                    # Hides the projectile
                    proj.hideturtle()
                    # Removes the projectile
                    player_projectiles.all_projectiles.remove(proj)
                    scoreboard.update_scoreboard()

        player_left = player.xcor() - 30
        player_right = player.xcor() + 30
        player_top = player.ycor() + 20
        player_bottom = player.ycor() - 20

        # Game ends in defeat if the player is hit by a projectile
        for proj in invader_projectiles.all_projectiles:
            if player_left < proj.xcor() < player_right and player_bottom < proj.ycor() < player_top:
                scoreboard.defeat()
                game_is_on = False

        screen.ontimer(game_loop, 10)


game_loop()
screen.exitonclick()
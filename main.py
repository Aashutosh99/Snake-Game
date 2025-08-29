"""
Snake Game Implementation using Turtle Graphics.

This module sets up the game window, initializes the snake, food, and scoreboard,
and runs the main game loop. The game includes:
- Snake movement and growth
- Food collision detection and repositioning
- Wall boundary wrapping (snake reappears on opposite side)
- Self-collision detection with game reset
"""

from turtle import Screen
from snake import Snake
from food import Food
from scoreboard import Scoreboard
import time


# ---------------------- Setup Screen ----------------------
screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("#98FF98")
screen.title("My Snake Game")
screen.tracer(0)  # Disable auto-refresh for smoother gameplay


# ---------------------- Initialize Objects ----------------------
snake = Snake()
food = Food()
score_board = Scoreboard()

# Keyboard controls
screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")


# ---------------------- Main Game Loop ----------------------
game_is_on = True

while game_is_on:
    screen.update()
    time.sleep(0.1)
    snake.move()

    # Collision with food
    if snake.head.distance(food) < 15:
        snake.head.shapesize(2, 1)       # Temporary growth effect
        screen.update()
        time.sleep(0.1)
        snake.reset_head()               # Reset head size
        score_board.increase_score()
        snake.extend()
        food.refresh_food()

    # Collision with wall (wrap-around)
    if snake.head.xcor() > 300:
        snake.head.goto(-300, snake.head.ycor())
    if snake.head.xcor() < -300:
        snake.head.goto(300, snake.head.ycor())
    if snake.head.ycor() > 300:
        snake.head.goto(snake.head.xcor(), -300)
    if snake.head.ycor() < -300:
        snake.head.goto(snake.head.xcor(), 300)

    # Collision with itself
    for square in snake.squares[1:]:
        if snake.head.distance(square) < 5:
            snake.head.color("Red")      # Indicate collision
            screen.update()
            time.sleep(4)
            score_board.reset()
            snake.reset_snake()


# ---------------------- Exit ----------------------
screen.exitonclick()

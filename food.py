"""
Food module for Snake Game.

Handles:
- Creating food object
- Randomly repositioning food on the game screen
"""

import random
from turtle import Turtle


class Food(Turtle):
    """Represents the food item that the snake can eat."""

    def __init__(self):
        """Initialize the food with appearance and behavior settings."""
        super().__init__()
        self.shape("circle")
        self.penup()
        self.color("brown")
        self.shapesize(0.5, 0.5)   # Scale down food size
        self.speed("fastest")

    def refresh_food(self):
        """Move the food to a new random position on the screen."""
        self.goto(random.randint(-270, 270), random.randint(-270, 270))

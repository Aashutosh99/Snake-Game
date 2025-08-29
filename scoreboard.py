"""
Scoreboard module for Snake Game.

Handles:
- Displaying current score and high score
- Updating score after eating food
- Resetting score when the snake collides
- Persisting high score across game sessions
"""

from turtle import Turtle

ALIGNMENT = "center"
FONT = ("Courier", 24, "normal")


class Scoreboard(Turtle):
    """Manages the scoreboard display and high score tracking."""

    def __init__(self):
        """Initialize scoreboard with current score and load high score from file."""
        super().__init__()
        self.color("Black")
        self.penup()
        self.hideturtle()

        # Ensure data.txt exists and contains a valid score
        try:
            with open("data.txt", mode="r") as file:
                high_score = file.read().strip()
                self.high_score = int(high_score) if high_score else 0
        except FileNotFoundError:
            self.high_score = 0
            with open("data.txt", mode="w") as file:
                file.write("0")

        self.score = 0
        self.goto(0, 260)
        self.update_scoreboard()

    def update_scoreboard(self):
        """Update the scoreboard with the current score and high score."""
        self.clear()
        self.write(f"Score: {self.score}  High score: {self.high_score}",
                   align=ALIGNMENT, font=FONT)

    def reset(self):
        """Reset the score and update high score if necessary."""
        if self.score > self.high_score:
            self.high_score = self.score
            with open("data.txt", mode="w") as file:
                file.write(str(self.high_score))
        self.score = 0
        self.update_scoreboard()

    def increase_score(self):
        """Increase current score by 1 and refresh scoreboard display."""
        self.score += 1
        self.update_scoreboard()

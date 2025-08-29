"""
Snake module for Snake Game.

Handles:
- Snake creation and movement
- Direction control
- Growth when eating food
- Resetting after collision
"""

from turtle import Turtle

# Constants for snake setup and movement
STARTING_POSITION = [(0, 0), (-20, 0), (-40, 0)]
MOVING_POSITION = 20
RIGHT = 0
LEFT = 180
UP = 90
DOWN = 270


class Snake:
    """Represents the snake in the Snake Game."""

    def __init__(self):
        """Initialize the snake with starting segments and set up the head."""
        self.squares = []
        self.create_snake()
        self.head = self.squares[0]
        self.head.shape("circle")
        self.head.shapesize(1, 2)

    def create_snake(self):
        """Create the initial snake body using predefined starting positions."""
        for position in STARTING_POSITION:
            self.add_square(position)

    def add_square(self, position):
        """Add a new square (segment) to the snake at a given position."""
        new_square = Turtle("square")
        new_square.shapesize(1, 1)
        new_square.color("DarkGreen")
        new_square.speed("fastest")
        new_square.penup()
        new_square.goto(position)
        self.squares.append(new_square)

    def extend(self):
        """Extend the snake by adding a new segment at the tail."""
        self.add_square(self.squares[-1].position())

    def move(self):
        """Move the snake forward, shifting each segment to follow the previous one."""
        for square_num in range(len(self.squares) - 1, 0, -1):
            new_x = self.squares[square_num - 1].xcor()
            new_y = self.squares[square_num - 1].ycor()
            self.squares[square_num].goto(new_x, new_y)
        self.head.forward(MOVING_POSITION)

    def right(self):
        """Turn the snake right (if not moving left)."""
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)

    def left(self):
        """Turn the snake left (if not moving right)."""
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)

    def up(self):
        """Turn the snake upward (if not moving down)."""
        if self.head.heading() != DOWN:
            self.head.setheading(UP)

    def down(self):
        """Turn the snake downward (if not moving up)."""
        if self.head.heading() != UP:
            self.head.setheading(DOWN)

    def reset_snake(self):
        """Reset the snake after collision by clearing and recreating it."""
        for square in self.squares:
            square.goto(1000, 1000)  # Move segments off-screen
        self.squares.clear()
        self.create_snake()
        self.head = self.squares[0]
        self.reset_head()
        self.move()

    def reset_head(self):
        """Reset the head’s appearance to default."""
        self.head.shape("circle")
        self.head.color("DarkGreen")
        self.head.shapesize(1, 2)

# Rainbow Benzene Spiral using Turtle Graphics
from turtle import *

# Set up drawing speed and background
speed(0)
bgcolor('black')

# Define color list for rainbow effect
Colors = ['red', 'purple', 'blue', 'green', 'orange', 'yellow']

# Create a turtle pen
Pen = Pen()

# Adjustable spiral size
MaxLength = 250  # Increase or decrease this value to change spiral size

# Draw the rainbow benzene pattern
for Step in range(MaxLength):
    Pen.pencolor(Colors[Step % 6])      # Cycle through colors
    Pen.width(Step // 100 + 1)          # Gradually increase pen width
    Pen.forward(Step)                   # Move forward based on step number
    Pen.left(59)                        # Turn left to create hexagon-like spiral

# Keep window open until manually closed
done()

# Import all turtle graphics functions
from turtle import *

# Import HSV to RGB color conversion function
from colorsys import *

# Set the turtle drawing speed to the maximum (0 = fastest)
speed(0)

# Set the background color of the window to black
bgcolor('black')

# Initialize hue value (used for generating rainbow colors)
h = 0

# Main loop: draw 75 colorful patterns
for i in range(75):

    # Set the current drawing color using HSV color model
    # hsv_to_rgb(h, 1, 1) converts hue (h) to RGB color
    color(hsv_to_rgb(h, 1, 1))

    # Slightly increase the hue to change color gradually each iteration
    h += 0.014

    # Rotate the turtle left by 1 degree
    left(1)

    # Move the turtle forward by 1 unit
    forward(1)

    # Inner loop: draw 3 overlapping circles for each step
    for j in range(3):
        # Slightly turn left before drawing each circle
        left(2)

        # Draw a circle of radius 150 units
        circle(150)

        # Hide the turtle cursor for a cleaner look
        hideturtle()

# Finish drawing and keep the window open until manually closed
done()

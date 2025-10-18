import random
from turtle import *

# Setup the turtle screen
setup(600, 600)  # Size of the window (width, height)
setworldcoordinates(-6, -1, 5, 11)  # Set the coordinate system for plotting
tracer(0)  # Turn off automatic screen updates for faster drawing
bgcolor("black")  # Background color of the screen

p = (0, 0)  # Starting point for the fern (x, y)
penup()  # Do not draw lines; we will use dots instead

# Generate 100,000 points to form the fern
for i in range(100000):
    goto(p)  # Move turtle to the current point
    dot(2, '#00AF00')  # Draw a green dot (size 2, color #00AF00)
    
    # Generate a random number to decide which transformation to apply
    r = random.uniform(0, 1)
    
    # Apply one of the four affine transformations
    if r < 0.01:
        # Stem transformation: compress vertically
        p = (0, 0.16 * p[1])
    elif r < 0.86:
        # Largest transformation: main leaf section
        p = (0.85 * p[0] + 0.04 * p[1], -0.04 * p[0] + 0.85 * p[1] + 1.6)
    elif r < 0.93:
        # Left small leaflet
        p = (0.20 * p[0] - 0.26 * p[1], 0.23 * p[0] + 0.22 * p[1] + 1.6)
    else:
        # Right small leaflet
        p = (-0.15 * p[0] + 0.28 * p[1], 0.26 * p[0] + 0.24 * p[1] + 0.44)
    
    # Update the screen every 1000 points to speed up drawing
    if i % 1000 == 0:
        update()

done()  # Finish the turtle graphics

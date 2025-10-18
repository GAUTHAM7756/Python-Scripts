from turtle import *
import random

# Set up the turtle screen and speed
speed(0)  # slower speed (1=slowest, 10=faster, 0=instant)
bgcolor('black')
colormode(255)

def DrawStars(n, x, angle):
    for i in range(n):
        # Random color
        a = random.randint(0, 255)
        b = random.randint(0, 255)
        c = random.randint(0, 255)
        pencolor(a, b, c)
        fillcolor(a, b, c)

        begin_fill()
        # Draw a 5-pointed star
        for j in range(5):     
            forward(5 * n - 5 * i)
            right(x)
            forward(5 * n - 5 * i)
            right(72 - x)
        end_fill()

        # Rotate for next star
        right(angle)

# Parameters
n = 20      # number of stars
x = 72      # exterior angle of each star
angle = 18  # rotation angle between stars

DrawStars(n, x, angle)

# Keep window open until manually closed
done()

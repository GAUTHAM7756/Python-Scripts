from turtle import *

# Setup
speed(5)
bgcolor("black")
hideturtle()

# Draw apple body
penup()
goto(0, -100)  # Move turtle to bottom of apple
pendown()
color("red")
begin_fill()
circle(100)     # Red apple body
end_fill()

# Draw stem
penup()
goto(-15, 100)  # Position stem at top center
pendown()
color("saddlebrown")
pensize(15)
right(90)
forward(40)

# Draw leaf
penup()
goto(-40, 130)  # Position leaf beside stem
pendown()
color("green")
begin_fill()
right(45)
circle(30, 90)
left(90)
circle(30, 90)
end_fill()

done()


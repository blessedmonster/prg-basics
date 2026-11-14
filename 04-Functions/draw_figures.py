import figures
import turtle

window = turtle.Screen()
window.bgcolor("lightgreen")

pen = turtle.Turtle()
pen.speed(5)

def move_to(x, y):
    pen.penup()
    pen.goto(x, y)
    pen.pendown()

move_to(-200, 150)
figures.draw_square(pen, 60)
move_to(100, 150)
figures.draw_square(pen, 80)

move_to(-200, 0)
figures.draw_triangle(pen, 70)
move_to(100, 0)
figures.draw_triangle(pen, 90)

move_to(-200, -100)
figures.draw_rectangle(pen, 100, 50)
move_to(100, -100)
figures.draw_rectangle(pen, 120, 60)

pen.hideturtle()
window.mainloop()

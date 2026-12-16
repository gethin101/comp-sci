import turtle
from turtle import *

screen = turtle.Screen()
screen.bgcolor("#2673bf")
screen.setup(1920, 1080)
t = turtle.Turtle()
t.speed(0)

def draw_rectangle(width, height, x, y, colour):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.color(colour)
    t.begin_fill()
    for i in range(2):
        t.forward(width)
        t.left(90)
        t.forward(height)
        t.left(90)
    t.end_fill()

def draw_triangle(size, x, y, colour):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.color(colour)
    t.begin_fill()
    for i in range(3):
        t.forward(size)
        t.left(120)
    t.end_fill()

def draw_bauble(diameter, x, y, colour):
    goto(x, y)
    color(colour)
    pendown()
    begin_fill()
    circle(diameter)
    end_fill()
    penup()


def draw_square():
    pendown()
    begin_fill()
    turtle.forward(40)
    turtle.right(90)
    turtle.forward(40)
    turtle.right(90)
    turtle.forward(40)
    turtle.right(90)
    turtle.forward(40)
    end_fill()
   

def snowball(time, x, y, colour, diameter):
    speed(time)
    penup()
    goto(x, y)
    color(colour)
    begin_fill()
    pendown()
    circle(diameter)
    end_fill()
   
speed(20)
draw_rectangle(40, 60, -20, -150, "saddlebrown")
draw_triangle(200, -100, -90, "forestgreen")
draw_triangle(200, -100, -45, "forestgreen")
draw_triangle(200, -100, 0, "forestgreen")
penup()

speed(40)
draw_bauble(7, -97, -2, "red")
draw_bauble(7, -97, -50, "blue")
draw_bauble(7, -97, -95, "white")
draw_bauble(7, 97, -2, "white")
draw_bauble(7, 97, -50, "red")
draw_bauble(7, 97, -95, "blue")


goto(-30, 170)
turtle.left(45)
color("gold")
draw_square()

   
snowball(100, -200, -200, "white", 10)
snowball(100, -50, 250, "white", 8)
snowball(100, 300, 300, "white", 7)
snowball(100, 350, -250, "white", 5)
snowball(100, -260, 375, "white", 12)
penup()

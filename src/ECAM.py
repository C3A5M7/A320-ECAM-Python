from turtle import *
from keyboard import *
from time import *


def start():
    bgcolor('MidnightBlue')
    color('chartreuse')
    

def default_screen():
    color('White')
    penup()
    goto(-300,-100)
    pendown()
    forward(600)
    penup()
    setheading(-90)
    goto(75,-100)
    pendown()
    forward(200)
    setheading(0)



def Circular_Gauge(X,Y,Size):
    color('White')
    penup()
    goto(X,Y)
    pendown()
    circle(Size)    






screen = Screen()
screen.setup(width=500, height=500)
speed(0)
tracer(0,0)
start()
Circular_Gauge(-100,90,40)
Circular_Gauge(100,90,40)
default_screen()
tracer(1,0)
sleep(10)





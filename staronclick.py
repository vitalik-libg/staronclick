from turtle import*
from random import*

w = Screen()
w.bgcolor("dark blue")

def star(x,y):
    t = Turtle()
    t.hideturtle()
    t.speed(0)
    t.pensize(4)
    t.color("yellow")
    
    t.up()
    t.goto(x,y)
    t.down()
    
    n = randint(5,7)
    t.lt(randint(1,100))
    l = randint(5,10)
    
    for i in range(n):
        t.fd(l)
        t.bk(l)
        t.lt(360/n)
        
    del t
    
w.onclick(star)
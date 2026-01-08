from turtle import Turtle ,Screen
import turtle
import random as r
import time

screen=Screen()
rectangle_shape=((0,0),(20,0),(20,-60),(0,-60))

diamond_shape = ((0, 0), (10, 10), (20, 0), (10, -10))

my_shape = ((0, 0), (10, 10), (20, 0))

turtle.register_shape('rectangle',rectangle_shape)
turtle.register_shape("diamond",diamond_shape)
turtle.register_shape("my_shape",my_shape)
peter=Turtle(shape='square')

vicky=Turtle(shape='square')

tim=Turtle(shape='square')

tim.up()

tom=Turtle()
tom.hideturtle()
tom.up()
tom.goto(0,300)
tom.color('white')
i=0
tom.write(f"score={i}",align="center",font=('ariel',20,"normal"))
turtle_objects=[tim,peter,vicky]
x=0
y=0
for t in turtle_objects:
   t.color("white")
   t.penup()
   t.goto(x,y)
   x-=20
   print(x)


jerry=Turtle()
jerry.up()
jerry.hideturtle()
jerry.color('blue')
jerry.goto(0,0)

jerry.dot(10)
def f():
    if tim.heading() !=180:
     tim.setheading(0)

def u():
    if tim.heading() !=270:
     tim.setheading(90)

def b():
    if tim.heading() !=0:
     tim.setheading(180)

def d():
    if tim.heading() !=90:
     tim.setheading(270)

screen=Screen()
screen.listen()
screen.onkey(key="Up",fun=u)
screen.onkey(key="Down",fun=d)
screen.onkey(key="Right",fun=f)
screen.onkey(key='Left',fun=b)
screen.bgcolor('black')
screen.setup(width=1000,height=800)

turtle.tracer(0)
while True:
    turtle.update()
    for t in range(2,0,-1):
         new_x=turtle_objects[t-1].xcor()
         new_y=turtle_objects[t-1].ycor()
         turtle_objects[t].goto(new_x,new_y)
         time.sleep(0.1)
    turtle_objects[0].fd(20)
    
    
    x=r.randint(-490,490)
    y=r.randint(-390,390)
    
    if tim.xcor()>=500 or tim.xcor()<=-500 or tim.ycor()>=400 or tim.ycor()<=-400:
        break

    if tim.xcor()==jerry.xcor() and tim.ycor()==jerry.ycor():
        jerry.clear()
        jerry.dot(x,y)
screen.exitonclick()
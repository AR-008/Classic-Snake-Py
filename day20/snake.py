
POSITION=[(0,0),(-20,0),(-40,0)]
from turtle import Turtle
import turtle
import time
#turtles=[]
class Snake:
    turtle.tracer(0)
    def __init__(self) -> None:
        self.turtles=[]
        self.create_snake()
        self.head=self.turtles[0]
        #self.sleep_time=0.1
        

    def create_snake(self):
        for position in POSITION:
            t=Turtle("square")
            t.color("brown")
            t.penup()
            t.goto(position)
            self.turtles.append(t)
            turtle.update()
    
    def snake_movement(self):
        
        
        for i in range(len(self.turtles)-1,0,-1):
            new_x=self.turtles[i-1].xcor()
            new_y=self.turtles[i-1].ycor()
            self.turtles[i].goto(new_x,new_y)
        
        # if self.sleep_time>=0.1:
        #     time.sleep(self.sleep_time)
        time.sleep(.1)
        turtle.update()
        self.head.fd(20)
        turtle.update()
       
             
        
        
    def add_body(self):
                t=Turtle("square")
                t.penup()
                t.color("brown")
                self.turtles.append(t)
               
    def snake_collition(self):
         for i in self.turtles[1:]:
              if self.head.distance(i)<15:
                   
                   return True
    def reset_x(self):
         x=-(self.head.xcor())
         y=self.head.ycor()
         self.head.goto(x,y)
    def reset_y(self):
         x=self.head.xcor()
         y=-(self.head.ycor())
         self.head.goto(x,y)
    def right(self):
        if self.head.heading() !=180:
            self.head.setheading(0)

    def up(self):
        if self.head.heading() !=270:
            self.head.setheading(90)

    def left(self):
        if self.head.heading() != 0:    
            self.head.setheading(180)

    def down(self):
        if self.head.heading() !=90:
            self.head.setheading(270)

         
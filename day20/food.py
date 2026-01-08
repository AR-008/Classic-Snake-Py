
from turtle import Turtle
import random

class Food(Turtle):
    def __init__(self) -> None:
        super().__init__()
        self.hideturtle()
        self.penup()
        self.color("blue")
        self.speed(0)
        position=(random.randint(-475,475),random.randint(-375,375))
        self.goto(position)
        self.dot(10)
        
        

    
        
        

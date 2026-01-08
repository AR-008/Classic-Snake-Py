from turtle import Turtle,Screen

from snake import Snake
from food import Food

from score import Score


snake_1=Snake()

screen=Screen()

screen.listen()
screen.onkey(key="Up",fun=snake_1.up)
screen.onkey(key="Down",fun=snake_1.down)
screen.onkey(key="Right",fun=snake_1.right)
screen.onkey(key="Left",fun=snake_1.left)

def game_over():
    t=Turtle()
    t.hideturtle()
    t.up()
    t.color("white")
    t.write("GAME OVER",align="center",font=("Arial",20,"normal"))

screen.setup(height=800,width=1000)
screen.bgcolor("black")

food=Food()
score=Score()
score.score_board()
while True:
    
    snake_1.snake_movement()
    
    if snake_1.head.distance(food)<15:
        score.score_count+=1
        snake_1.add_body()
        food.clear()
        food=Food()
        score.score_board()
    if snake_1.head.xcor()>490 or snake_1.head.xcor()<-490 :
        snake_1.reset_x()
    if snake_1.head.ycor()>390 or snake_1.head.ycor()<-390:
        snake_1.reset_y()
    if snake_1.snake_collition():
        score.reset_score()
       
        game_over()
        
        break
        
        
   
    

# colors = ['red', 'yellow', 'green', 'blue']

# for i in range(10):
#     turtle.speed(0)
#     turtle.color(colors[i % 4])
#     turtle.fd(100)
#     turtle.rt(30)
#     turtle.fd(50)
#     turtle.penup()
#     turtle.goto(0, 0)
#     turtle.pendown()
#     turtle.rt(3)
    # Add something here to change the color a little bit
  
#print(Turtle().__module__)

        # POSITION=[(0,0),(-20,0),-40,0]
        # for _ in range(3):
        #     print(POSITION[_])
screen.exitonclick()





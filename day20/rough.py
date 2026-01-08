from turtle import Turtle,Screen
import turtle
import time
import os

# with open("text_file.txt","r") as file:
#     content=file.read()
#     print(content)
i=1
file_path=os.path.join(os.getcwd(),"text_file.txt")
file_path1="C:\\Users\\ARUN\\OneDrive\\Desktop\\python-files\\100 days of programe\\day20\\data.txt"
with open(file_path1,"r") as file:
    content=file.read()
    print(content)

# with open(file_path1,"w")as file:
#     file.write(str(i))


with open(file_path1,"r") as file:
    content=file.read()
    


num=int(content)
print(num+1)








# tim=Turtle(shape="square")
# tim.color("white")
# screen=Screen()
# screen.bgcolor("black")

# tim.penup()
# tim.hideturtle()
# tim.goto(0,300)
# i=0
# def f():
#  global i
#  tim.clear()
#  tim.write(f"score ={i}",False, align="center" ,font=("ariel",20,"normal"))
 
#  i+=1
# screen.listen()
# screen.onkey(key='i',fun=f)
# # tim.write((0,0), True)

# # tim.forward(100)
# #screen.title("welcome to the game")



# jerry=Turtle()
# jerry.up()
# jerry.hideturtle()
# jerry.color('blue')
# jerry.goto(400,300)

# jerry.dot(10)
# screen.exitonclick()

# turtle.home()
# turtle.begin_poly()
# turtle.up()
# turtle.fd(50)
# turtle.left(90)
# turtle.fd(10)
# turtle.left(90)
# turtle.fd(50)
# turtle.left(90)
# turtle.fd(10)
# turtle.end_poly()
# p = turtle.get_poly()
# turtle.register_shape("myFavouriteShape", p)
# turtle.shape("myFavouriteShape")
# turtle.shape("square")
# def turn(x, y):
#     turtle.fd(50)

# turtle.onclick(turn)  # Now clicking into the turtle will turn it.
# #turtle.onclick(None)
# def turn(x, y):
#     turtle.fd(10)

# turtle.onclick(turn)


# screen.exitonclick()
# turtle.done()
# tim.up()
# tom=tim.clone()
# tom.up()
# tom.color("white")
# tom.goto(-20,0)
# jerry=tim.clone()
# jerry.color("white")
# jerry.up()
# jerry.goto(-40,0)
# turtle_objects=[tim,tom,jerry]
# for t in turtle_objects:
#    t.speed(0)

# def f():
#     if tim.heading() !=180 and tim.heading() !=0:
#      tim.setheading(0)
#      tim.fd(40)

#      tom.setheading(0)
#      tom.goto(tim.xcor()-20,tim.ycor())
     

#      jerry.setheading(0)
#      jerry.goto(tim.xcor()-40,tim.ycor())
#      #turtle.update()

# list1=[1,2,3,4,5,6,7,8,9,0]
# print(list1[-1:0:-1])
     

# def u():
    # j=0
    # t=0
    # if tim.heading() !=270 and tim.heading() !=90:
    #     for i in range(len(turtle_objects)):
    #         turtle_objects.fd(t)
    #         turtle_objects[i].setheading(90)
    #         turtle_objects[i].fd(40-j)
    #         j-=20
    #         t+=20


       










#     if tim.heading() !=270 and tim.heading() !=90:
#      jerry.fd(20)
#      tom.fd(20)
#      tim.setheading(90)
#      tim.fd(20)
#      tom.setheading(90)
#      jerry.fd(20)
#      tom.fd(20)
#      jerry.setheading(90)
#      tim.fd(20)
    
#    # turtle.update()
    
    
     
# def b():
#     if tim.heading() !=0 and tim.heading() !=180:
#      tim.setheading(180)
#      tim.fd(40)

#      tom.setheading(180)
#      tom.goto(tim.xcor()+20,tim.ycor())
     
#      jerry.setheading(180)
#      jerry.goto(tim.xcor()+40,tim.ycor())
#      #turtle.update()

# def d():
#     if tim.heading() !=90 and tim.heading() !=270:
#      tim.setheading(270)
#      tim.fd(40)
#      tom.setheading(270)
#      tom.goto(tim.xcor(),tim.ycor()+20)
     
#      jerry.setheading(270)
#      jerry.goto(tim.xcor(),tim.ycor()+40)
#     # turtle.update()

# screen.listen()
# screen.onkey(key="w",fun=u)
# screen.onkey(key="s",fun=d)
# screen.onkey(key="d",fun=f)
# screen.onkey(key='a',fun=b)


# screen.setup(height=800,width=1000)
# turtle.tracer(0)
# while True:
#    turtle.update()
#    for t in range(2,0,-1):
#      new_x=turtle_objects[t-1].xcor()
#      new_y=turtle_objects[t-1].ycor()
#      turtle_objects[t].goto(new_x,new_y)
#      time.sleep(0.1)
#    turtle_objects[0].fd(20)
#    turtle_objects[0].left(90)
      
#    if tim.xcor()>=500 or tim.xcor()<=-500 or tim.ycor()>=400 or tim.ycor()<=-400:
#         break 
   
    
    
    



# screen.exitonclick()
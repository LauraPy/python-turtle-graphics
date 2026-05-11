import turtle
#clcoding.com
color=["red", "yellow","blue","red","yellow","blue"]
t=turtle.Pen()
turtle.bgcolor("black")
t.speed(0.5)
for x in range(360):
   t.pencolor(color[x%6])
   t.width(x//100+1)
   t.forward(x)
   t.left(60)

#-------------------------Turtle game------------------

from turtle import *
import random
import time

#create a pen and draw lines using Turtle()
#we use same Turtle() to create a varioys objects for a game

#mole mash  game 
#circles objects 
# 1 pkayer whch moves randoly inside circles
#when mouse is pressed on player give score.


#screen 
s=getscreen()
#size screen
s.setup(width=400, height=400)
s.title("Wack-a-Mole")
s.tracer(0) # Turn off animations so the circles draw instantly
#circle shape
c=Turtle()
c.shape("circle")
c.shapesize(stretch_wid=4, stretch_len=4)
c.color('black')
c.penup()
c.goto(100, 100)
c=Turtle()
c.shape("circle")
c.shapesize(stretch_wid=4, stretch_len=4)
c.color('black')
c.penup()
c.goto(0, 100)
c=Turtle()
c.shape("circle")
c.shapesize(stretch_wid=4, stretch_len=4)
c.color('black')
c.penup()
c.goto(-100, 100)
c=Turtle()
c.shape("circle")
c.shapesize(stretch_wid=4, stretch_len=4)
c.color('black')
c.penup()
c.goto(100, 0)
c=Turtle()
c.shape("circle")
c.shapesize(stretch_wid=4, stretch_len=4)
c.color('black')
c.penup()
c.goto(0, 0)
c=Turtle()
c.shape("circle")
c.shapesize(stretch_wid=4, stretch_len=4)
c.color('black')
c.penup()
c.goto(-100, 0)
c=Turtle()
c.shape("circle")
c.shapesize(stretch_wid=4, stretch_len=4)
c.color('black')
c.penup()
c.goto(100, -100)
c=Turtle()
c.shape("circle")
c.shapesize(stretch_wid=4, stretch_len=4)
c.color('black')
c.penup()
c.goto(0, -100)
c=Turtle()
c.shape("circle")
c.shapesize(stretch_wid=4, stretch_len=4)
c.color('black')
c.penup()
c.goto(-100,-100)


#player
p=Turtle()
p.shape("turtle")
p.shapesize(stretch_wid=2, stretch_len=2) # Made slightly larger to match hole sizes
p.color("green")
p.penup()
p.goto(100, 100)

p2=Turtle()
p2.shape("turtle")
p2.shapesize(stretch_wid=2, stretch_len=2) # Made slightly larger to match hole sizes
p2.color("red")
p2.penup()
p2.goto(100, 100)

score1=0
#score turtle
sc=Turtle()
sc.penup()
sc.goto(-175, 150)
sc.hideturtle()
sc.write("Score : " + str(score1), font=("Arial", 20))


Positions=[(100, 100), (0, 100), (-100, 100), (-100, -100), (0, -100), (100, -100), (100, 0), (0, 0), (-100, 0)]
Positions2=[(-100, -100), (0, -100), (-100, 100), (100, 100), (0, 100), (100, -100), (-100, 0), (0, 0), (100, 0)]

def move_player():
    x, y = random.choice(Positions) 
    x2, y2 = random.choice(Positions2)
    p.goto(x, y)
    p2.goto(x2, y2)
    s.update() 
def hit(x, y):
    global score1
    score1 += 1
    sc.clear()
    sc.write("Score : " + str(score1), font=("Arial", 20))
def move():
    move_player()
    s.ontimer(move, 1000)# recurssion means when own functin is called inside itself crates a infinute looppm.oonvelick

move()
p.onclick(hit) 
p2.onclick(hit) 



gameover = False
while not gameover:
    if score1==100: 
        gameover=True
        s.clear()
        e=Turtle()
        e.penup()
        e.goto(-30, 0)
        e.hideturtle()
        e.color("green")
        e.write("YOU WIN", font=("Arial", 50))
        time.sleep(5)
        bye()
    s.update()
done()
 


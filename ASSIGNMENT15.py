from turtle import *
import random

# 1. Screen Setup
s = getscreen()
s.setup(width=400, height=400)
s.title("Eat-a-apple")
s.bgcolor("black")  # Dark background makes colors pop
s.tracer(0)

# 2. Score Tracker Setup
score = 0
score_display = Turtle()
score_display.color("white")
score_display.penup()
score_display.hideturtle()
score_display.goto(0, 160)

def update_score_text():
    score_display.clear()
    score_display.write(f"Score: {score}", align="center", font=("Arial", 16, "bold"))

update_score_text()

# 3. Player Setup (Green Turtle)
p = Turtle()
p.shape("turtle")
p.shapesize(stretch_wid=2, stretch_len=2)
p.color("green")
p.penup()
p.goto(0, 0)

# 4. Apple Setup (Red Circle)
apple = Turtle()
apple.shape("circle")
apple.color("red")
apple.penup()

def move_apple():
    x = random.randint(-170, 170)
    y = random.randint(-170, 170)
    apple.goto(x, y)

move_apple()

# 5. Movement Mechanics (Arrow Keys)
def move_up():
    p.setheading(90)
    p.forward(20)

def move_down():
    p.setheading(270)
    p.forward(20)

def move_left():
    p.setheading(180)
    p.forward(20)

def move_right():
    p.setheading(0)
    p.forward(20)


s.listen()
s.onkey(move_up, "Up")
s.onkey(move_down, "Down")
s.onkey(move_left, "Left")
s.onkey(move_right, "Right")

while True:

    if p.distance(apple) < 25:
        score += 1
        update_score_text()
        move_apple()
        
    s.update()

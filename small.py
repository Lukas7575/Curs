import turtle
import time
import random

win = turtle.Screen()
win.title("Змейка растет!")
win.bgcolor("black")
win.setup(width=600, height=600)
win.tracer(0)

head = turtle.Turtle("square")
head.color("green")
head.penup()
head.direction = "stop"

food = turtle.Turtle("circle")
food.color("red")
food.penup()
food.goto(0, 100)


segments = []

def go_up(): 
    if head.direction != "down": head.direction = "up"
def go_down(): 
    if head.direction != "up": head.direction = "down"
def go_left(): 
    if head.direction != "right": head.direction = "left"
def go_right(): 
    if head.direction != "left": head.direction = "right"

win.listen()
win.onkeypress(go_up, "Up")
win.onkeypress(go_down, "Down")
win.onkeypress(go_left, "Left")
win.onkeypress(go_right, "Right")

while True:
    win.update()

    
    if abs(head.xcor()) > 290 or abs(head.ycor()) > 290:
        time.sleep(1)
        head.goto(0, 0)
        head.direction = "stop"
        for s in segments: s.goto(1000, 1000)
        segments.clear()

   
    if head.distance(food) < 20:
        food.goto(random.randint(-280, 280), random.randint(-280, 280))
        
        
        new_segment = turtle.Turtle("square")
        new_segment.color("grey")
        new_segment.penup()
        segments.append(new_segment)

    for i in range(len(segments)-1, 0, -1):
        segments[i].goto(segments[i-1].xcor(), segments[i-1].ycor())

    if len(segments) > 0:
        segments[0].goto(head.xcor(), head.ycor())

    
    if head.direction == "up": head.sety(head.ycor() + 20)
    if head.direction == "down": head.sety(head.ycor() - 20)
    if head.direction == "left": head.setx(head.xcor() - 20)
    if head.direction == "right": head.setx(head.xcor() + 20)


    for s in segments:
        if s.distance(head) < 20:
            time.sleep(1)
            head.goto(0, 0)
            head.direction = "stop"
            for seg in segments: seg.goto(1000, 1000)
            segments.clear()

    time.sleep(0.1)
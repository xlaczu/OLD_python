import turtle

wm = turtle.Screen()
wm.title("pong")
wm.bgcolor("black")
wm.setup(width=800, height=600)
wm.tracer(0)

score_a = 0
score_b = 0

# paddle a

paddle_a = turtle.Turtle()
paddle_a.speed(0)
paddle_a.shape("square")
paddle_a.shapesize(stretch_wid=5, stretch_len=1)
paddle_a.color("blue")
paddle_a.penup()
paddle_a.goto(-350, 10)

# paddle b

paddle_b = turtle.Turtle()
paddle_b.speed(0)
paddle_b.shape("square")
paddle_b.shapesize(stretch_wid=5, stretch_len=1)
paddle_b.color("red")
paddle_b.penup()
paddle_b.goto(330, 10)

# ball

ball = turtle.Turtle()
ball.speed(0)
ball.shape("square")
ball.color("purple")
ball.penup()
ball.goto(-10, 10)
ball.dx = 0.5
ball.dy = 0.5

#pen

pen = turtle.Turtle()
pen.speed(0)
pen.penup()
pen.color("white")
pen.hideturtle()
pen.goto(0, 260)
pen.write("Player A: 0  ball speed: 0.5  Player B: 0", align="center", font=("Papyrus", 20, "normal"))

# outlines
line1 = turtle.Turtle()
line1.speed(0)
line1.penup()
line1.color("purple")
line1.shape("square")
line1.shapesize(0.1, 40)
line1.goto(0, 300)

line2 = turtle.Turtle()
line2.speed(0)
line2.penup()
line2.color("purple")
line2.shape("square")
line2.shapesize(0.1, 40)
line2.goto(0, -300)

line3 = turtle.Turtle()
line3.speed(0)
line3.penup()
line3.color("red")
line3.shape("square")
line3.shapesize(30, 0.1)
line3.goto(400, 0)

line4 = turtle.Turtle()
line4.speed(0)
line4.penup()
line4.color("blue")
line4.shape("square")
line4.shapesize(30, 0.1)
line4.goto(-400, 0)

# functions


def pddl_a_up():
    if paddle_a.ycor() < 240:
        y = paddle_a.ycor()
        y += 20
        paddle_a.sety(y)


def pddl_a_down():
    if paddle_a.ycor() > -240:
        y = paddle_a.ycor()
        y -= 20
        paddle_a.sety(y)


def pddl_b_up():
    if paddle_b.ycor() < 240:
        y = paddle_b.ycor()
        y += 20
        paddle_b.sety(y)


def pddl_b_down():
    if paddle_b.ycor() > -240:
        y = paddle_b.ycor()
        y -= 20
        paddle_b.sety(y)

# key bindings

wm.listen()
wm.onkeypress(pddl_a_up, "w")
wm.onkeypress(pddl_a_up, "W")
wm.onkeypress(pddl_a_down, "s")
wm.onkeypress(pddl_a_down, "S")
wm.onkeypress(pddl_b_up, "Up")
wm.onkeypress(pddl_b_down, "Down")

# main loop

while True:
    wm.update()

    # ball movement
    ball.setx(ball.xcor() + ball.dx)
    ball.sety(ball.ycor() + ball.dy)

    #border checking
    if ball.ycor() > 290:
        ball.sety(290)
        ball.dy *= -1
    elif ball.ycor() < -280:
        ball.sety(-280)
        ball.dy *= -1
    elif ball.xcor() > 390:
        ball.goto(0, 0)
        ball.dx *= -1
        score_a += 1
        ball.dx = 0.5
        ball.dy = 0.5
        pen.clear()
        pen.write("Player A: {}  ball speed: {}  Player B: {}".format(score_a, ball.dx, score_b), align="center", font=("Papyrus", 20, "normal"))
    elif ball.xcor() < -390:
        ball.goto(0, 0)
        ball.dx *= -1
        score_b += 1
        ball.dx = 0.5
        ball.dy = 0.5
        paddle_b.goto(330, 10)
        paddle_a.goto(-350, 10)
        pen.clear()
        pen.write("Player A: {}  ball speed: {}  Player B: {}".format(score_a, ball.dx, score_b), align="center", font=("Papyrus", 20, "normal"))



    # ball and paddle colision

    if ((ball.xcor() > 310) and (ball.xcor() < 340)) and ((ball.ycor() < paddle_b.ycor() + 50) and (ball.ycor() > paddle_b.ycor() - 50)):
        ball.dx *= -1
        ball.setx(310)
        pen.clear()
        pen.write("Player A: {}  ball speed: {}  Player B: {}".format(score_a, ball.dx, score_b), align="center", font=("Papyrus", 20, "normal"))

    if ((ball.xcor() < -330) and (ball.xcor() > -360)) and ((ball.ycor() < paddle_a.ycor() + 50) and (ball.ycor() > paddle_a.ycor() - 50)):
        ball.dx *= -1
        ball.setx(-330)
        pen.clear()
        pen.write("Player A: {}  ball speed: {}  Player B: {}".format(score_a, ball.dx, score_b), align="center", font=("Papyrus", 20, "normal"))

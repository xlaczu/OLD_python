import turtle
from os import path
import random
import time

x=random.randrange(0,1700)
y=random.randrange(0,820)

wn = turtle.Screen()
wn.setup(width=220,height=183,startx=x,starty=y)
wn.title("2137")
wn.bgcolor("blue")


wn.addshape("D:\\puilpit\\moje\\zdj\\zdj\\2137\\tenor (2).gif")

a = 1

myImage = turtle.Turtle()
myImage.speed(0) #so it will draw the image instantly
myImage.shape("D:\\puilpit\\moje\\zdj\\zdj\\2137\\tenor (2).gif") #give your object the image
myImage.penup() #if you dont do this, it will draw a line
myImage.goto(0,0) #give your image a location


while True:
    while a < 100:

        rootwindow = wn.getcanvas().winfo_toplevel()
        rootwindow.call('wm', 'attributes', '.', '-topmost', '1')

        wn.update() #update your window
        x = random.randrange(0, 1700)
        y = random.randrange(0, 820)
        wn.setup(width=220, height=183, startx=x, starty=y)
        time.sleep(0.3)
        a += 1
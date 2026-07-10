from pyKey import *
import time    
import keyboard
import mouse
import pyperclip

tryb = ""

x_tryb1 = 0
x_tryb2 = 0
x_tryb3 = 0
x_tryb4 = 0
x_tryb5 = 0

time.sleep(2)

while True:
    print("1 - fnaf world: farmienie postaci\n"
          "2 - fnaf world: freddy in space gun spam\n"
          "3 - Enter The Gungeon: szybki strzał\n"
          "4 - Mc world eater\n"
          "5 - gta 5 afk\n "
          "0 - showKeys\n"
          "??? - ???\n")
    try:
        tryb = int(input("wybierz tryb: "))
    except:
        print("\n\nMUST BE A NUMBER")

    if tryb == 1 or tryb == 2 or tryb == 3 or tryb == 0 or tryb == 2137 or tryb == 4 or tryb == 5:
        print("\n\n\n")
        break
    else:
        print("\n\nNO MODE FOUND\n\n")


if int(tryb) == 0:
    showKeys()

elif int(tryb) == 1:



    print("buttons pressed:  'W', 'R'\n"
          "time between presses:  0.1 sec.\n"
          "toggle button:  'F1'\n")

    while True:

        if x_tryb1 == 1:
            pressKey("W")
            pressKey("R")
            time.sleep(0.05)
            releaseKey("W")
            releaseKey("R")
            time.sleep(0.05)
        else:
            time.sleep(0.1)

        if keyboard.is_pressed("F1") and x_tryb1 == 0:
                x_tryb1 = 1
                time.sleep(0.5)

        if keyboard.is_pressed("F1") and x_tryb1 == 1:
            x_tryb1 = 0
            time.sleep(0.5)

elif int(tryb) == 2:

    print("buttons pressed:  'X'\n"
          "time between presses:  0.08 sec.\n"
          "toggle button:  'F1'\n")

    while True:

        if x_tryb2 == 1:
            press('x',0.04)
            time.sleep(0.04)
        else:
            time.sleep(0.1)

        if keyboard.is_pressed("F1") and x_tryb2 == 0:
            x_tryb2 = 1
            time.sleep(0.5)

        if keyboard.is_pressed("F1") and x_tryb2 == 1:
            x_tryb2 = 0
            time.sleep(0.5)

elif int(tryb) == 3:

    print("buttons pressed:  'Mouse left'\n"
          "time between presses: 0.2 sec.\n"
          "toggle button:  'K'\n")

    while True:

        if x_tryb3 == 1:
            mouse.click("left")
            time.sleep(0.1)
        else:
            time.sleep(0.1)

        if keyboard.is_pressed("k") and x_tryb3 == 0:
            x_tryb3 = 1
            time.sleep(0.5)

        if keyboard.is_pressed("k") and x_tryb3 == 1:
            x_tryb3 = 0
            time.sleep(0.5)

elif int(tryb) == 4:

    print("buttons pressed:  'D', 'T', 'CTRL', 'V', 'ENTER'\n"
          "time between presses:  0.1 sec.\n"
          "toggle button:  'F1'\n")

    pyperclip.copy('/fill ~-8 ~-100 ~-8 ~8 ~10 ~8 minecraft:air')

    while True:

        if x_tryb4 == 1:
            pressKey("D")
            time.sleep(1)
            releaseKey("D")
            time.sleep(0.1)
            pressKey("T")
            time.sleep(0.1)
            releaseKey("T")
            time.sleep(0.1)
            pressKey("CTRL")
            time.sleep(0.1)
            pressKey("V")
            time.sleep(0.1)
            pressKey("ENTER")
            time.sleep(0.1)
            releaseKey("CTRL")
            releaseKey("V")
            time.sleep(0.1)
            releaseKey("ENTER")

        else:
            time.sleep(0.1)

        if keyboard.is_pressed("F1") and x_tryb4 == 0:
            x_tryb4 = 1
            time.sleep(0.5)

        if keyboard.is_pressed("F1") and x_tryb4 == 1:
            x_tryb4 = 0
            time.sleep(0.5)

elif int(tryb) == 5:

    print("buttons pressed:  'A', 'S'\n"
          "time between presses:   0sec.\n"
          "toggle button:  'F1'\n")

    while True:

        if x_tryb5 == 1:
            pressKey("A")
            pressKey("S")
            time.sleep(0.1)

        else:
            time.sleep(0.1)

        if keyboard.is_pressed("F1") and x_tryb5 == 0:
            x_tryb5 = 1
            time.sleep(0.5)

        if keyboard.is_pressed("F1") and x_tryb5 == 1:
            x_tryb5 = 0
            releaseKey("S")
            releaseKey("A")
            time.sleep(0.5)

if int(tryb) == 2137:
    a = open("big middle finger.txt","r")
    a = a.read()
    print(a)

a = input("\n\n\n\n\n\npress enter to exit: ")
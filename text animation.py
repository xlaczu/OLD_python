import random
from pyKey import press
import time
a = 0
txt = input()
time_ = 0
text = txt.replace(" ", "!")
#print(text)
time.sleep(1)
while True:
    try:
        time_ = random.randrange(1, 2)
        time_ = int(time_) / 10
        letter = text[a]
        if letter == "!":
            press('SPACEBAR', time_)
        else:
            press(letter, time_)
        a+=1
    except:
        print('\nfin')
        break

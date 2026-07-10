import os
import random

i = 0

while i<=5:
    path = "D:\\puilpit\\moje\\prace\\programy\\pycharm\\zdjecia"
    files = os.listdir(path)
    print(files)
    d = random.choice(files)
    os.startfile(d)
    i += 1


#while i<=5:
#    path= "/zdjecia"
#    files=os.listdir(path)
#    d=random.choice(files)
#    os.startfile(d)
#    i += 1
import cv2
import numpy as np
from PIL import Image
import time

path = input("podaj śćieżkę: \n")

while True:
    function = input("1:kodowanie\n2:dekodowanie\n")
    try:
        if int(function) == 1 or int(function) == 2:
            break
        else:
            print('anwser must be 1 or 2\n')
    except:
        print('anwser must be 1 or 2\n')

pasword = input("podaj hasło:\n")
for l in range(len(pasword)):
    pasword = pasword + str(ord(pasword[l]))
pos = 0
number = 0
#for x in range(len(pasword)):
#    number += str(ord(pasword[x]))



img = Image.open(path)
img_width = img.size[0]
img_height = img.size[1]
img_size = img.size
img_format = str(img.format)
img_list = list(img.getdata())
img_coded_list = []
img_coded = []


for tup in img_list:
    img_coded_list.append(list(tup))

if int(function) == 1:
    for i in range(len(pasword)):

        pos = 0

        for x in range(len(img_coded_list)):

            number = ord(pasword[pos])

            if pos < len(pasword) - 1:
                pos += 1
            elif pos == len(pasword) - 1:
                pos = 0

            for y in range(len(img_coded_list[x])):
                z = 255 - img_coded_list[x][y] + number
                if z < 0:
                    z + 256
                img_coded_list[x][y] = z

if int(function) == 2:
    for i in range(len(pasword)):

        pos = 0

        for x in range(len(img_coded_list)):

            number = ord(pasword[pos])

            if pos < len(pasword) - 1:
                pos += 1
            elif pos == len(pasword) - 1:
                pos = 0

            for y in range(len(img_coded_list[x])):
                z = 255 - (img_coded_list[x][y] - number)
                if z < 0:
                    z + 256
                img_coded_list[x][y] = z

for tup in img_coded_list:
    img_coded.append(tuple(tup))


print(img_list[1][1])
print(img_coded)

img.show()
time.sleep(1)

print(img_format)

img_new = Image.new("RGB", (img_width, img_height))
img_new.putdata(img_coded)
img_new.show()

save = input('save?\n\ny\\n\n')
if save == "y":
    while True:
        try:
            s_path = input("save path: \n")
            s_name = input('save name: \n')
            s_path = str(s_path) + "\\" + s_name + "." + img_format
            img_new.save(s_path)
            break
        except:
            print("incorrect path and/or name.\n make sure your path is correct and \nthe file name includes image extension.\n")
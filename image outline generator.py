from PIL import Image
import time
path = input("podaj śćieżkę: \n")
#path = "D:\\puilpit\\moje\\zdj\\zdj\\0.jpg"

img = Image.open(path)
img_list = list(img.getdata())
img_width = img.size[0]
img_height = img.size[1]
img_list_avg = []

print(img_width)

time.sleep(1)

for x in range(len(img_list)):
    print(img_list[x])
    pixel = img_list[x]
    avg = int((pixel[0] + pixel[1] + pixel[2]) / 3)
    if avg > 10:
        avg = avg / 10
        avg = int(avg) * 10
    print(avg)
    img_list_avg.append(avg)

print(img_list_avg)


img_new = Image.new("RGB", (img_width, img_height))
img_new.putdata(img_list_avg)
img_new.show()
time.sleep(10)

for x in range(len(img_list_avg)):
    pixel = img_list_avg[x]

    if 20 > pixel - img_list_avg[x - 1] > -20:
        print("nie jest różny")
    else:
        img_list[x] = 0
        print('jest')
    if x > img_width and 20 > pixel - img_list_avg[x - img_width] > -20:
        print("nie jest różny")
    else:
        img_list[x] = 0
        print('jest')

img_new = Image.new("RGB", (img_width, img_height))
img_new.putdata(img_list)
img_new.show()
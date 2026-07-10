from PIL import Image

i = 0

while i < 10:
    image = Image.open('image.png')
    image.show()
    i += 1
    
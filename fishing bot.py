import cv2 as cv
import numpy as np
from PIL import ImageGrab
from win32gui import FindWindow, GetWindowRect
import cv2
import time
import turtle
import mouse

time.sleep(5)

tryb = 1
time_no_red = 0
złowienia = 0
k = 0
s_s = 0


def nothing(x):
    pass


def pozycja_okna():
    window_handle = FindWindow(None, "Minecraft 1.19.2")
    if int(window_handle) != int("198490"):
        window_handle = FindWindow(None, "Minecraft 1.19.2 - Singleplayer")
        if int(window_handle) != int("198490"):
            window_handle = FindWindow(None, "Minecraft 1.19.2 - Multiplayer (3rd-party Server)")
            if int(window_handle) != int("198490"):
                window_handle = FindWindow(None, "Lunar Client 1.20.1 (v2.10.9-2339")
    print(window_handle)
    window_rect = GetWindowRect(window_handle)
    print(window_rect)
    # (0, 0, 800, 600)
    return window_rect


while tryb == 0:

    s_s = cv.waitKey(5)
    if int(k) == int(117):
        s_s = 0
        tryb = 1

pozycja_okna()

while tryb == 1:
    img = ImageGrab.grab(bbox=(pozycja_okna()))
    img_np = np.array(img)
    frame = cv.cvtColor(img_np, cv.COLOR_BGR2RGB)
    hsv = cv.cvtColor(frame, cv.COLOR_BGR2HSV)
    lower_range = np.array([0, 195, 200])
    upper_range = np.array([0, 255, 255])
    mask = cv.inRange(hsv, lower_range, upper_range)
    res = cv.bitwise_and(frame, frame, mask=mask)
    # cv.imshow('frame', frame)
    # cv.imshow('mask', mask)
    cv.imshow('res', res)

    detect = np.sum(res)
    #print(detect)
    if detect > 0:
        red_detected = 1
        time_no_red = 0
    else:
        red_detected = 0
        time_no_red += 1
    if int(time_no_red) > int(5):
        mouse.click('right')
        time_no_red = 0
        złowienia += 0.5
    #print(time_no_red)

    k = cv.waitKey(2.5)
    if int(k) == int(27):
        break
    #print(k)

    s_s = cv.waitKey(2.5)
    if int(k) == int(117):
        s_s = 0
        tryb = 0

if tryb == 2:
    cv2.namedWindow("Trackbars")
    cv2.createTrackbar("L - H", "Trackbars", 0, 179, nothing)
    cv2.createTrackbar("L - S", "Trackbars", 0, 255, nothing)
    cv2.createTrackbar("L - V", "Trackbars", 0, 255, nothing)
    cv2.createTrackbar("U - H", "Trackbars", 179, 179, nothing)
    cv2.createTrackbar("U - S", "Trackbars", 255, 255, nothing)
    cv2.createTrackbar("U - V", "Trackbars", 255, 255, nothing)

while tryb == 2:  # tryb poprawiania kolorów maski

    img = ImageGrab.grab(bbox=(pozycja_okna()))
    img_np = np.array(img)
    frame = cv.cvtColor(img_np, cv.COLOR_BGR2RGB)
    hsv = cv.cvtColor(frame, cv.COLOR_BGR2HSV)

    l_h = cv2.getTrackbarPos("L - H", "Trackbars")
    l_s = cv2.getTrackbarPos("L - S", "Trackbars")
    l_v = cv2.getTrackbarPos("L - V", "Trackbars")
    u_h = cv2.getTrackbarPos("U - H", "Trackbars")
    u_s = cv2.getTrackbarPos("U - S", "Trackbars")
    u_v = cv2.getTrackbarPos("U - V", "Trackbars")

    lower_range = np.array([l_h, l_s, l_v])
    upper_range = np.array([u_h, u_s, u_v])
    mask = cv.inRange(hsv, lower_range, upper_range)
    res = cv.bitwise_and(frame, frame, mask=mask)
    cv.imshow('res', res)

    key = cv2.waitKey(1)
    if key == 27:
        break
    if key == ord('s'):
        thearray = [[l_h, l_s, l_v], [u_h, u_s, u_v]]
        print(thearray)
cv.destroyAllWindows()

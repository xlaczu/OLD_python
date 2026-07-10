from pyKey import *
import time

showKeys()
time.sleep(2)

a = 1

while True:
    if a == 9:
        press('NUM0', 2)
        press('1', 0)
        a=1
    elif a == 8:
        press('NUM0', 2)
        pressKey('G')
        time.sleep(1)
        releaseKey('G')
        a=a+1
    elif a == 7:
        press('NUM0', 2)
        pressKey('8')
        time.sleep(1)
        releaseKey('8')
        a=a+1
    elif a == 6:
        press('NUM0', 2)
        pressKey('7')
        time.sleep(1)
        releaseKey('7')
        a=a+1
    elif a == 5:
        press('NUM0', 2)
        pressKey('6')
        time.sleep(1)
        releaseKey('6')
        a=a+1
    elif a == 4:
        press('NUM0', 2)
        pressKey('5')
        time.sleep(1)
        releaseKey('5')
        a=a+1
    elif a == 3:
        press('NUM0', 2)
        pressKey('4')
        time.sleep(1)
        releaseKey('4')
        a=a+1
    elif a == 2:
        press('NUM0', 2)
        pressKey('3')
        time.sleep(1)
        releaseKey('3')
        a=a+1
    elif a == 1:
        press('NUM0', 2)
        pressKey('2')
        time.sleep(1)
        releaseKey('2')
        a=a+1
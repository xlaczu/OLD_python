import time
import sys

animation = 0

while animation < 10:
    if animation < 10:
        sys.stdout.write("\rloading: -")
        time.sleep(0.3)
        sys.stdout.write("\rloading: \\")
        time.sleep(0.3)
        sys.stdout.write("\rloading: |")
        time.sleep(0.3)
        sys.stdout.write("\rloading: /")
        time.sleep(0.3)
        animation += 1
    sys.stdout.write("\rdone")


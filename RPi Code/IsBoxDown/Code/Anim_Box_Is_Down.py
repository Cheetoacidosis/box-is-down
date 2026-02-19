import sys
import board
import time
from PIL import Image
from BoardDriver import BoxBoardDriver as Display

i2c = board.I2C()

# uncomment line if you are using Adafruit 16x9 Charlieplexed PWM LED Matrix
#display = adafruit_is31fl3731.Matrix(i2c)
# uncomment line if you are using Adafruit 16x9 Charlieplexed PWM LED Matrix
address = (0x74, 0x77)

display = Display(i2c=i2c)

# Check that the gif was specified
'''if len(sys.argv) < 2:
    print("No image file specified")
    print("Usage: python3 is31fl3731_pillow_animated_gif.py animated.gif")
    sys.exit()'''

# Open the gif
frame1 = Image.open("/home/pi/IsBoxDown/Code/Animation/F1.png")
frame2 = Image.open("/home/pi/IsBoxDown/Code/Animation/F2.png")
frame3 = Image.open("/home/pi/IsBoxDown/Code/Animation/F3.png")
frame4 = Image.open("/home/pi/IsBoxDown/Code/Animation/F4.png")
frame5 = Image.open("/home/pi/IsBoxDown/Code/Animation/F5.png")
frame6 = Image.open("/home/pi/IsBoxDown/Code/Animation/F6.png")
frame7 = Image.open("/home/pi/IsBoxDown/Code/Animation/F7.png")

frame1 = frame1.convert("L")
frame2 = frame2.convert("L")
frame3 = frame3.convert("L")
frame4 = frame4.convert("L")
frame5 = frame5.convert("L")
frame6 = frame6.convert("L")
frame7 = frame7.convert("L")


# Get the autoplay information from the gif
# S
delay = 0.5

loops = 1


frame_count = 4
    
  #load the framses 
display.image(frame1, frame=0)
display.image(frame2, frame=1)
display.image(frame3, frame=2)
display.image(frame4, frame=3)
display.image(frame5, frame=4)
display.image(frame6, frame=5)
display.image(frame7, frame=6)


# Using built-in autoplay causes the two halves to go out of sync
# display.autoplay(delay=delay, loops=loops)

# Manually change each frame:
while True:
    """""
    index = 0
    for index in range(frame_count):
    
        display.frame(frame=index, show=True)
        time.sleep(delay/1000) #delay in s
    """""
    display.frame(frame=0, show=True)
    time.sleep(delay) #delay in s
    display.frame(frame=1, show=True)
    time.sleep(delay) #delay in s
    display.frame(frame=2, show=True)
    time.sleep(delay) #delay in s
    display.frame(frame=3, show=True)
    time.sleep(delay) #delay in s
    display.frame(frame=4, show=True)
    time.sleep(delay) #delay in s
    display.frame(frame=5, show=True)
    time.sleep(delay) #delay in s
    display.frame(frame=6, show=True)
    time.sleep(delay) #delay in s
    
    
    display.sleep(True)
    time.sleep(delay)
    display.sleep(False)

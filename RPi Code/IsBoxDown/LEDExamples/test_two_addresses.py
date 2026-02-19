import board
import time #for sleeping only
from PIL import Image, ImageDraw, ImageFont

from adafruit_is31fl3731.charlie_bonnet import CharlieBonnet as Display

#Little Blinking animation, where you can select which I2C address to write to

i2c = board.I2C()  # uses board.SCL and board.SDA

AddressLeft = 0x74
AddressRight = 0x77

#Create LED matrix object
display1 = Display(i2c=i2c, address=AddressLeft)
display2 = Display(i2c=i2c, address=AddressRight)



AnimDelay = 500 #ms

#Load images using PIL
frame1_raw = Image.open("TestFrame1.png") #Open
frame2_raw = Image.open("TestFrame2.png") #Closed

#Convert to 256-bit mode, or "L" mode
frame1 = frame1_raw.convert("L")
frame2 = frame2_raw.convert("L")



#Load images into IS31
display1.image(frame1, frame=0)
display1.image(frame2, frame=1)
display1.image(frame1, frame=2)
display1.image(frame1, frame=3)
display1.image(frame1, frame=4)
display1.image(frame1, frame=5)
display1.image(frame1, frame=6)
display1.image(frame1, frame=7)

display2.image(frame1, frame=0)
display2.image(frame2, frame=1)
display2.image(frame1, frame=2)
display2.image(frame1, frame=3)
display2.image(frame1, frame=4)
display2.image(frame1, frame=5)
display2.image(frame1, frame=6)
display2.image(frame1, frame=7)

#Play the animation!
display1.autoplay(delay=AnimDelay, frames=5)
display2.autoplay(delay=AnimDelay, frames=5)


time.sleep(AnimDelay/1000*5*2)

#Turn off LEDs
display1.sleep(True)
display2.sleep(True)



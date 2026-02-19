import board
from PIL import Image, ImageDraw, ImageFont

from adafruit_is31fl3731.charlie_bonnet import CharlieBonnet as Display

#Little Blinking animation

#import images
#convert to whatever Adafruit needs
#store as frames on the IS31
#flick between them periodically

#num_images = 2 #number of frames, for the animation player
delay = 1 #ms?

#Load images using PIL
frame1_raw = Image.open("TestFrame1.png") #Open
frame2_raw = Image.open("TestFrame2.png") #Closed

#Convert to 256-bit mode, or "L" mode
frame1 = frame1_raw.convert("L")
frame2 = frame2_raw.convert("L")

i2c = board.I2C()  # uses board.SCL and board.SDA

#Create LED matrix object
display = Display(i2c)

#Load images into IS31
display.image(frame1, frame=0)
display.image(frame2, frame=1)
display.image(frame1, frame=2)
display.image(frame1, frame=3)
display.image(frame1, frame=4)
display.image(frame1, frame=5)
display.image(frame1, frame=6)
display.image(frame1, frame=7)

#Play the animation!
display.autoplay(delay=500, frames=5)
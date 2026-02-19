import sys
import board
from PIL import Image
from BoardDriver import BoxBoardDriver

i2c = board.I2C()

# my display driver
display = BoxBoardDriver(i2c=i2c)

# Open the image
frame = Image.open("Fuck.png")

# Convert
frame = frame.convert("L")

# Show that bitch
display.image(frame)
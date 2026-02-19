import sys
import board
from PIL import Image
from BoardDriver import BoxBoardDriver

i2c = board.I2C()

# my display driver
display = BoxBoardDriver(i2c=i2c)

display.sleep()
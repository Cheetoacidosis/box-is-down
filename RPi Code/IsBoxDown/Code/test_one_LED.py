"""
Ensure that every LED can turn on
"""

import board
from BoardDriver import BoxBoardDriver

# Interact  with the Pi's GPIO
i2c = board.I2C()

# my display driver
display = BoxBoardDriver(i2c=i2c)

# single pixel
display.pixel(
    x=31,
    y=8,
    color=1
    )
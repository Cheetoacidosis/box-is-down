"""
`CallieBoard`
====================================================

Python driver for two connected IS31FL3731 charlieplex ICs

* Author: Callie Kubesh

Implementation Notes
--------------------

**Hardware:**

* 


**Software and Dependencies:**

* Adafruit CircuitPython firmware for the supported boards:
  https://github.com/adafruit/circuitpython/releases

"""

# imports
from adafruit_is31fl3731 import IS31FL3731
import board as busio

try:
    import typing

    from typing import (
        TYPE_CHECKING,
        Iterable,
        List,
        Optional,
        Tuple,
    )

    from PIL import Image

except ImportError:
    pass

#The point of BoxBoardDriver is to take arguments exactly like Adafruit's charlie_bonnet, 
#and display them on the side-by-side matrices

#functions to implement:
# #init
# #image
# Frame
# #autoplay
# #sleep




class BoardHalf(IS31FL3731):
    width = 16
    height = 9

#THIS IS ENTIRELY COPIED FROM THE CHARLIEPLEX MATRIX, THERE IS A REAL CHANCE IT DOESNT WORK
#From my understanding, this turns a 2D reference to a pixel into a 1D spot within an array
    @staticmethod
    def pixel_addr(x, y):
        """Calulate the offset into the device array for x,y pixel"""
        # if x >= 8:
        #     return (x - 6) * 16 - (y + 1)
        # return (x + 1) * 16 + (7 - y)
        return x + y * 16


#Interpret commands to the whole board, and split them into separate commands for each IS31 chip
class BoxBoardDriver:

    width = 32
    height = 9

    def __init__(
            self,
            i2c: busio.I2C,
            frames: Optional[Iterable] = None,
            address: int = (0x74, 0x77)
            ):
        #Create the two BoardHalf devices for the left and right
        self.board_l = BoardHalf(i2c=i2c, address = address[0], frames=frames)
        self.board_r = BoardHalf(i2c=i2c, address = address[1], frames=frames)

    #Shutdown the board
    def sleep(self, value: bool = True) -> None:
        self.board_l.sleep(value)
        self.board_r.sleep(value)

    #Automatically play the animation
    def autoplay(
            self,
            delay: int = 0,
            loops: int = 0,
            frames: int = 0,
            ) -> None:
        self.board_l.autoplay(delay=delay, loops=loops, frames=frames)
        self.board_r.autoplay(delay=delay, loops=loops, frames=frames)

    def fill(
            self,
            color: Optional[int] = None,
            frame: Optional[int] = None,
            blink: bool = False,
        ):
        """
        Fill the display with a brightness level

        :param color: brightness 0->255
        :param blink: bool True to blink
        :param frame: int the frame to set the pixel, default 0
        """
        self.board_l.fill(color=color, blink=blink, frame=frame)
        self.board_r.fill(color=color, blink=blink, frame=frame)

    def pixel(
            self,
            x: int,
            y: int,
            color: Optional[int] = None,
            frame: Optional[int] = None,
            blink: bool = False,
            rotate: int = 0,
        ):
        """
        Set an individual pixel
        """

        if not ((0 <= x < self.width) 
                and (0 <= y < self.height)):
            raise ValueError("Pixel position exceeds display dimensions of ({self.width}x{self.height})")
        
        # Which half should it effect?
        if x < self.width/2:
            self.board_l.pixel(x=x, y=y, color=color, frame=frame, blink=blink, rotate=rotate)
        else:
            self.board_r.pixel(x=x-16, y=y, color=color, frame=frame, blink=blink, rotate=rotate)

    def image(
            self, 
            img: Image, 
            frame: Optional[int] = None, 
            blink: bool = False
        ) -> None:
        # Below copied from Adafruit IS31FL3731 driver
        """
        Split an image into two halves, and send over to the IS31 library

        Set buffer to value of Python Imaging Library image.  The image should
        be in 8-bit mode (L) and a size equal to the display size.

        :param img: Python Imaging Library image
        :param blink: True to blink
        :param frame: the frame to set the image, default 0
        """

        if img.mode != "L":
            raise ValueError("Image must be in mode L.")
        imwidth, imheight = img.size
        if imwidth != self.width or imheight != self.height:
            raise ValueError(
                f"Image must be same dimensions as display ({self.width}x{self.height})."
            )
        # End section copied from Adafruit IS31FL3731 driver

        # Split image into two halves 
        img_l = img.crop(box=[0, 0, self.width/2, self.height])
        img_r = img.crop(box=[self.width/2, 0, self.width, self.height])

        # Send to Adafruit IS31FL3731 driver
        self.board_l.image(img=img_l, frame=frame, blink=blink)
        self.board_r.image(img=img_r, frame=frame, blink=blink)


    def frame(
            self, 
            frame: Optional[int] = None, 
            show: bool = True
        ) -> Optional[int]:
        """
        Set the current frame to display

        Arguments:
            frame: int 0->7
            show: bool True to show the frame; False to not show.
        """
        self.board_l.frame(frame=frame, show=show)
        self.board_r.frame(frame=frame, show=show)
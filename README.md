# Box Is Down?
A device that does one thing - tells whether Box.com is down

## The Device
The device itself is a custom LED matrix PCB. The LEDs are wired in a Charlieplexed arrangement, and driven by two I2C-to-charlieplex LED driver ICs. The brains of the operation is a Raspberry Pi, which polls status.box.com to check for any issues with the service. 

## What I learned
Most devices that interface with a Raspberry Pi are "hats" for a reason - tradition. While the choice to put the Pi's headers on the bottom may mean better cooling performance, it came at the significant tradeoff of making the Pi incompatible with any other project. Almost every Pi interface expects the headers to be soldered to the top of the board, pointing up on the same side as the CPU. 

This meant that I had to rip the headers off of a Pi, and solder them to the back in order to complete this project. Very unfun. 

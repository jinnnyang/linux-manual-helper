---
title: "joystick_close(3): close joystick - Linux man page"
source: "https://linux.die.net/man/3/joystick_close"
---

# joystick_close(3) - Linux man page

## Name

joystick_close - close a joystick

## Synopsis

**#include <vgajoystick.h>**

**void joystick_close(int** *joydev* **);**

## Description

closes the joystick *joydev* which was opened with ***[joystick_init](https://linux.die.net/man/3/joystick_init)** (3)* .

*joydev* **= -1** closes all currently open joystick devices. Note that any calibration data is lost if you close a joystick.

## Caveats

This function is only available in ELF versions of svgalib. Due to backwards compatibility issues it cannot be used with shared a.out libs.

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)* , ***[joytest](https://linux.die.net/man/6/joytest)** (6)* , ***[mjoytest](https://linux.die.net/man/6/mjoytest)** (6)* , ***[joystick_init](https://linux.die.net/man/3/joystick_init)** (3)* , ***[joystick_update](https://linux.die.net/man/3/joystick_update)** (3)* , ***[joystick_sethandler](https://linux.die.net/man/3/joystick_sethandler)** (3)* , ***[joystick_setdefaulthandler](https://linux.die.net/man/3/joystick_setdefaulthandler)** (3)* , ***[joystick_getnumaxes](https://linux.die.net/man/3/joystick_getnumaxes)** (3)* , ***[joystick_getnumbuttons](https://linux.die.net/man/3/joystick_getnumbuttons)** (3)* , ***[joystick_getaxis](https://linux.die.net/man/3/joystick_getaxis)** (3)* , ***[joystick_getbutton](https://linux.die.net/man/3/joystick_getbutton)** (3)* , ***[joystick_button1](https://linux.die.net/man/3/joystick_button1)** (3)* , ***[joystick_getb1](https://linux.die.net/man/3/joystick_getb1)** (3)* , ***[joystick_x](https://linux.die.net/man/3/joystick_x)** (3)* , ***[joystick_getx](https://linux.die.net/man/3/joystick_getx)** (3)* .

## Author

The svgalib joystick handler was mostly done by Daniel Engstr\"om <[daniel.engstrom@riksnett.no](mailto:daniel.engstrom@riksnett.no)>. Multiple joystick, VC switching support and code to glue it into svgalib by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. Part of the code is based on code from C. Smith and Vojtech Pavlik.
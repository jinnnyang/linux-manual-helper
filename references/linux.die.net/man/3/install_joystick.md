---
title: install_joystick(3) - Linux man page
source: "https://linux.die.net/man/3/install_joystick"
---

# install_joystick(3) - Linux man page

## Name

install_joystick - Initialises the joystick. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int install_joystick(int type);**

## Description

Installs Allegro's joystick handler, and calibrates the centre position values. The type parameter should usually be JOY_TYPE_AUTODETECT, or see the platform specific documentation for a list of the available drivers. You must call this routine before using any other joystick functions, and you should make sure that all joysticks are in the middle position at the time. Example:

```
textout_centre_ex(screen, font,
                  "Center the joystick and press a key",
                  SCREEN_W/2, SCREEN_H/2, red_color, -1);
readkey();
if (install_joystick(JOY_TYPE_AUTODETECT) != 0)
   abort_on_error("Error initialising joystick!");
```

## Return Value

Returns zero on success. As soon as you have installed the joystick module, you will be able to read the button state and digital (on/off toggle) direction information, which may be enough for some games. If you want to get full analogue input, though, you need to use the calibrate_joystick() functions to measure the exact range of the inputs: see below.

## See Also

***[remove_joystick](https://linux.die.net/man/3/remove_joystick)** (3)* , ***[num_joysticks](https://linux.die.net/man/3/num_joysticks)** (3)* , ***[load_joystick_data](https://linux.die.net/man/3/load_joystick_data)** (3)* , ***[calibrate_joystick](https://linux.die.net/man/3/calibrate_joystick)** (3)* , ***[calibrate_joystick_name](https://linux.die.net/man/3/calibrate_joystick_name)** (3)* , ***[poll_joystick](https://linux.die.net/man/3/poll_joystick)** (3)* , ***[exjoy](https://linux.die.net/man/3/exjoy)** (3)*

## Referenced By

**[initialise_joystick](https://linux.die.net/man/3/initialise_joystick)** (3), **[joy](https://linux.die.net/man/3/joy)** (3)
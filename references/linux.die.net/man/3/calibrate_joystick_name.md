---
title: calibrate_joystick_name(3) - Linux man page
source: "https://linux.die.net/man/3/calibrate_joystick_name"
---

# calibrate_joystick_name(3) - Linux man page

## Name

calibrate_joystick_name - Returns the next calibration text string. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**const char *calibrate_joystick_name(int n);**

## Description

Pass the number of the joystick you want to calibrate as the parameter.

## Return Value

Returns a text description for the next type of calibration that will be done on the specified joystick, or NULL if no more calibration is required.

## See Also

***[install_joystick](https://linux.die.net/man/3/install_joystick)** (3)* , ***[calibrate_joystick](https://linux.die.net/man/3/calibrate_joystick)** (3)* , ***[joy](https://linux.die.net/man/3/joy)** (3)* , ***[num_joysticks](https://linux.die.net/man/3/num_joysticks)** (3)* , ***[exjoy](https://linux.die.net/man/3/exjoy)** (3)*
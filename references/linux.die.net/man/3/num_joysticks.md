---
title: num_joysticks(3) - Linux man page
source: "https://linux.die.net/man/3/num_joysticks"
---

# num_joysticks(3) - Linux man page

## Name

num_joysticks - Global variable saying how many joysticks there are. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**extern int num_joysticks;**

## Description

Global variable containing the number of active joystick devices. The current drivers support a maximum of eight controllers.

## See Also

***[install_joystick](https://linux.die.net/man/3/install_joystick)** (3)* , ***[joy](https://linux.die.net/man/3/joy)** (3)* , ***[exjoy](https://linux.die.net/man/3/exjoy)** (3)*

## Referenced By

**[calibrate_joystick](https://linux.die.net/man/3/calibrate_joystick)** (3), **[calibrate_joystick_name](https://linux.die.net/man/3/calibrate_joystick_name)** (3), **[poll_joystick](https://linux.die.net/man/3/poll_joystick)** (3)
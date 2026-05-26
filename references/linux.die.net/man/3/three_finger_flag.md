---
title: three_finger_flag(3) - Linux man page
source: "https://linux.die.net/man/3/three_finger_flag"
---

# three_finger_flag(3) - Linux man page

## Name

three_finger_flag - Flag to desactivate the emergency exit key combination. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**extern int three_finger_flag;**

## Description

The DJGPP keyboard handler provides an 'emergency exit' sequence which you can use to kill off your program. If you are running under DOS this is the three finger salute, ctrl+alt+del. Most multitasking OS's will trap this combination before it reaches the Allegro handler, in which case you can use the alternative ctrl+alt+end. If you want to disable this behaviour in release versions of your program, set this flag to FALSE.

## See Also

***[install_keyboard](https://linux.die.net/man/3/install_keyboard)** (3)*
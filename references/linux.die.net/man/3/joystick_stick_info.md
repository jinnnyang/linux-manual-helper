---
title: joystick_stick_info(3) - Linux man page
source: "https://linux.die.net/man/3/joystick_stick_info"
---

# joystick_stick_info(3) - Linux man page

## Name

JOYSTICK_STICK_INFO - Stores joystick stick information. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**typedef struct JOYSTICK_STICK_INFO**

## Description

```
int flags;                       - status flags for this
                                   input
int num_axis;                    - how many axes do we
                                   have? (note the misspelling)
JOYSTICK_AXIS_INFO axis[n];      - axis state information
char *name;                      - description of this
                                   input
```

Read chapter "Joystick routines" for a description on how to obtain/use this structure.

## See Also

***[joy](https://linux.die.net/man/3/joy)** (3)*
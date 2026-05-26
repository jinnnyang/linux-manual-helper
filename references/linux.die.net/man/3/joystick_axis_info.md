---
title: joystick_axis_info(3) - Linux man page
source: "https://linux.die.net/man/3/joystick_axis_info"
---

# joystick_axis_info(3) - Linux man page

## Name

JOYSTICK_AXIS_INFO - Stores joystick axis information. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**typedef struct JOYSTICK_AXIS_INFO**

## Description

```
int pos;                         - analogue axis position
int d1, d2;                      - digital axis position
char *name;                      - description of this axis
```

Read chapter "Joystick routines" for a description on how to obtain/use this structure.

## See Also

***[joy](https://linux.die.net/man/3/joy)** (3)*
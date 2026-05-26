---
title: joystick_button_info(3) - Linux man page
source: "https://linux.die.net/man/3/joystick_button_info"
---

# joystick_button_info(3) - Linux man page

## Name

JOYSTICK_BUTTON_INFO - Stores joystick button information. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**typedef struct JOYSTICK_BUTTON_INFO**

## Description

```
int b;                           - boolean on/off flag
char *name;                      - description of this
                                   button
```

Read chapter "Joystick routines" for a description on how to obtain/use this structure.

## See Also

***[joy](https://linux.die.net/man/3/joy)** (3)*
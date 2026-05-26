---
title: joystick_info(3) - Linux man page
source: "https://linux.die.net/man/3/joystick_info"
---

# joystick_info(3) - Linux man page

## Name

JOYSTICK_INFO - Stores information about joysticks. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**typedef struct JOYSTICK_INFO**

## Description

```
int flags;                       - status flags for this
                                   joystick
int num_sticks;                  - how many stick inputs?
int num_buttons;                 - how many buttons?
JOYSTICK_STICK_INFO stick[n];    - stick state information
JOYSTICK_BUTTON_INFO button[n];  - button state information
```

Read chapter "Joystick routines" for a description on how to obtain/use this structure.

## See Also

***[joy](https://linux.die.net/man/3/joy)** (3)*
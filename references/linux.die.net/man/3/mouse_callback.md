---
title: mouse_callback(3) - Linux man page
source: "https://linux.die.net/man/3/mouse_callback"
---

# mouse_callback(3) - Linux man page

## Name

mouse_callback - User specified mouse callback. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**extern void (*mouse_callback)(int flags);**

## Description

Called by the interrupt handler whenever the mouse moves or one of the buttons changes state. This function must be in locked memory, and must execute _very_ quickly! It is passed the event flags that triggered the call, which is a bitmask containing any of the values MOUSE_FLAG_MOVE, MOUSE_FLAG_LEFT_DOWN, MOUSE_FLAG_LEFT_UP, MOUSE_FLAG_RIGHT_DOWN, MOUSE_FLAG_RIGHT_UP, MOUSE_FLAG_MIDDLE_DOWN, MOUSE_FLAG_MIDDLE_UP, and MOUSE_FLAG_MOVE_Z. Note that even if the mouse has more than three buttons, only the first three can be trapped using a callback.

## See Also

***[install_mouse](https://linux.die.net/man/3/install_mouse)** (3)*
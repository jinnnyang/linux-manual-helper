---
title: disable_hardware_cursor(3) - Linux man page
source: "https://linux.die.net/man/3/disable_hardware_cursor"
---

# disable_hardware_cursor(3) - Linux man page

## Name

disable_hardware_cursor - Disables the OS hardware cursor. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void disable_hardware_cursor(void);**

## Description

After calling this function, Allegro will be responsible for drawing the mouse cursor rather than the operating system. On some platforms calling enable_hardware_cursor() makes the return values of get_mouse_mickeys() unreliable. After calling this function, get_mouse_mickeys() returns reliable results again.

## See Also

***[install_mouse](https://linux.die.net/man/3/install_mouse)** (3)* , ***[show_mouse](https://linux.die.net/man/3/show_mouse)** (3)* , ***[set_mouse_sprite](https://linux.die.net/man/3/set_mouse_sprite)** (3)* , ***[get_mouse_mickeys](https://linux.die.net/man/3/get_mouse_mickeys)** (3)* , ***[gfx_capabilities](https://linux.die.net/man/3/gfx_capabilities)** (3)* , ***[enable_hardware_cursor](https://linux.die.net/man/3/enable_hardware_cursor)** (3)*
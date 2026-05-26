---
title: extimer(3) - Linux man page
source: "https://linux.die.net/man/3/extimer"
---

# extimer(3) - Linux man page

## Name

extimer - Using the timer (delays and interrupts). Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**Example extimer**

## Description

This program demonstrates how to use the timer routines. These can be a bit of a pain, because you have to be sure you lock all the memory that is used inside your interrupt handlers. The first part of the example shows a basic use of timing using the blocking function rest(). The second part shows how to use three timers with different frequencies in a non blocking way.

## See Also

***[end_of_function](https://linux.die.net/man/3/end_of_function)** (3)* , ***[end_of_main](https://linux.die.net/man/3/end_of_main)** (3)* , ***[lock_function](https://linux.die.net/man/3/lock_function)** (3)* , ***[lock_variable](https://linux.die.net/man/3/lock_variable)** (3)* , ***[screen_w](https://linux.die.net/man/3/screen_w)** (3)* , ***[allegro_error](https://linux.die.net/man/3/allegro_error)** (3)* , ***[allegro_init](https://linux.die.net/man/3/allegro_init)** (3)* , ***[allegro_message](https://linux.die.net/man/3/allegro_message)** (3)* , ***[clear_to_color](https://linux.die.net/man/3/clear_to_color)** (3)* , ***[desktop_palette](https://linux.die.net/man/3/desktop_palette)** (3)* , ***[font](https://linux.die.net/man/3/font)** (3)* , ***[install_int](https://linux.die.net/man/3/install_int)** (3)* , ***[install_int_ex](https://linux.die.net/man/3/install_int_ex)** (3)* , ***[install_keyboard](https://linux.die.net/man/3/install_keyboard)** (3)* , ***[install_timer](https://linux.die.net/man/3/install_timer)** (3)* , ***[key](https://linux.die.net/man/3/key)** (3)* , ***[keypressed](https://linux.die.net/man/3/keypressed)** (3)* , ***[makecol](https://linux.die.net/man/3/makecol)** (3)* , ***[readkey](https://linux.die.net/man/3/readkey)** (3)* , ***[rest](https://linux.die.net/man/3/rest)** (3)* , ***[screen](https://linux.die.net/man/3/screen)** (3)* , ***[set_gfx_mode](https://linux.die.net/man/3/set_gfx_mode)** (3)* , ***[set_palette](https://linux.die.net/man/3/set_palette)** (3)* , ***[textprintf_centre_ex](https://linux.die.net/man/3/textprintf_centre_ex)** (3)*
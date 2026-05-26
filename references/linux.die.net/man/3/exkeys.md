---
title: exkeys(3) - Linux man page
source: "https://linux.die.net/man/3/exkeys"
---

# exkeys(3) - Linux man page

## Name

exkeys - How to get input from the keyboard in different ways. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**Example exkeys**

## Description

This program demonstrates how to access the keyboard. The first part shows the basic use of readkey(). The second part shows how to extract the ASCII value. Next come the scancodes. The fourth test detects modifier keys like alt or shift. The fifth test requires some focus to be passed. The final step shows how to use the global key array to read simultaneous keypresses. The last method to detect key presses are keyboard callbacks. This is demonstrated by by installing a keyboard callback, which marks all pressed keys by drawing to a grid.

## See Also

***[end_of_function](https://linux.die.net/man/3/end_of_function)** (3)* , ***[end_of_main](https://linux.die.net/man/3/end_of_main)** (3)* , ***[lock_function](https://linux.die.net/man/3/lock_function)** (3)* , ***[screen_h](https://linux.die.net/man/3/screen_h)** (3)* , ***[screen_w](https://linux.die.net/man/3/screen_w)** (3)* , ***[acquire_screen](https://linux.die.net/man/3/acquire_screen)** (3)* , ***[allegro_error](https://linux.die.net/man/3/allegro_error)** (3)* , ***[allegro_init](https://linux.die.net/man/3/allegro_init)** (3)* , ***[allegro_message](https://linux.die.net/man/3/allegro_message)** (3)* , ***[blit](https://linux.die.net/man/3/blit)** (3)* , ***[clear_keybuf](https://linux.die.net/man/3/clear_keybuf)** (3)* , ***[clear_to_color](https://linux.die.net/man/3/clear_to_color)** (3)* , ***[desktop_palette](https://linux.die.net/man/3/desktop_palette)** (3)* , ***[font](https://linux.die.net/man/3/font)** (3)* , ***[install_keyboard](https://linux.die.net/man/3/install_keyboard)** (3)* , ***[install_timer](https://linux.die.net/man/3/install_timer)** (3)* , ***[key](https://linux.die.net/man/3/key)** (3)* , ***[key_shifts](https://linux.die.net/man/3/key_shifts)** (3)* , ***[keyboard_lowlevel_callback](https://linux.die.net/man/3/keyboard_lowlevel_callback)** (3)* , ***[keypressed](https://linux.die.net/man/3/keypressed)** (3)* , ***[makecol](https://linux.die.net/man/3/makecol)** (3)* , ***[readkey](https://linux.die.net/man/3/readkey)** (3)* , ***[rectfill](https://linux.die.net/man/3/rectfill)** (3)* , ***[release_screen](https://linux.die.net/man/3/release_screen)** (3)* , ***[rest](https://linux.die.net/man/3/rest)** (3)* , ***[scancode_to_name](https://linux.die.net/man/3/scancode_to_name)** (3)* , ***[screen](https://linux.die.net/man/3/screen)** (3)* , ***[set_gfx_mode](https://linux.die.net/man/3/set_gfx_mode)** (3)* , ***[set_palette](https://linux.die.net/man/3/set_palette)** (3)* , ***[textprintf_centre_ex](https://linux.die.net/man/3/textprintf_centre_ex)** (3)* , ***[textprintf_ex](https://linux.die.net/man/3/textprintf_ex)** (3)* , ***[ureadkey](https://linux.die.net/man/3/ureadkey)** (3)* , ***[usprintf](https://linux.die.net/man/3/usprintf)** (3)* , ***[ustrzncpy](https://linux.die.net/man/3/ustrzncpy)** (3)*
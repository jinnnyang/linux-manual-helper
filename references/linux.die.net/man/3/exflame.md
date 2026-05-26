---
title: exflame(3) - Linux man page
source: "https://linux.die.net/man/3/exflame"
---

# exflame(3) - Linux man page

## Name

exflame - How to write directly to video memory improving performance. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**Example exflame**

## Description

This program demonstrates how to write directly to video memory. It implements a simple fire effect, first by calling getpixel() and putpixel(), then by accessing video memory directly a byte at a time, and finally using block memory copy operations.

## See Also

***[end_of_main](https://linux.die.net/man/3/end_of_main)** (3)* , ***[palette](https://linux.die.net/man/3/palette)** (3)* , ***[screen_h](https://linux.die.net/man/3/screen_h)** (3)* , ***[screen_w](https://linux.die.net/man/3/screen_w)** (3)* , ***[acquire_screen](https://linux.die.net/man/3/acquire_screen)** (3)* , ***[allegro_error](https://linux.die.net/man/3/allegro_error)** (3)* , ***[allegro_init](https://linux.die.net/man/3/allegro_init)** (3)* , ***[allegro_message](https://linux.die.net/man/3/allegro_message)** (3)* , ***[bmp_read_line](https://linux.die.net/man/3/bmp_read_line)** (3)* , ***[bmp_unwrite_line](https://linux.die.net/man/3/bmp_unwrite_line)** (3)* , ***[bmp_write_line](https://linux.die.net/man/3/bmp_write_line)** (3)* , ***[clear_keybuf](https://linux.die.net/man/3/clear_keybuf)** (3)* , ***[font](https://linux.die.net/man/3/font)** (3)* , ***[getpixel](https://linux.die.net/man/3/getpixel)** (3)* , ***[install_keyboard](https://linux.die.net/man/3/install_keyboard)** (3)* , ***[keypressed](https://linux.die.net/man/3/keypressed)** (3)* , ***[line](https://linux.die.net/man/3/line)** (3)* , ***[makecol](https://linux.die.net/man/3/makecol)** (3)* , ***[putpixel](https://linux.die.net/man/3/putpixel)** (3)* , ***[release_screen](https://linux.die.net/man/3/release_screen)** (3)* , ***[screen](https://linux.die.net/man/3/screen)** (3)* , ***[set_gfx_mode](https://linux.die.net/man/3/set_gfx_mode)** (3)* , ***[set_palette](https://linux.die.net/man/3/set_palette)** (3)* , ***[textout_ex](https://linux.die.net/man/3/textout_ex)** (3)*
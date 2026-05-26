---
title: exswitch(3) - Linux man page
source: "https://linux.die.net/man/3/exswitch"
---

# exswitch(3) - Linux man page

## Name

exswitch - Controlling the console switch mode for background running. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**Example exswitch**

## Description

This program shows how to control the console switching mode, and let your program run in the background. These functions don't apply to every platform and driver, for example you can't control the switching mode from a DOS program.

Yes, I know the fractal drawing is very slow: that's the point! This is so you can easily check whether it goes on working in the background after you switch away from the app.

Depending on the type of selected switching mode, you will see whether the contents of the screen are preserved or not.

## See Also

***[bitmap](https://linux.die.net/man/3/bitmap)** (3)* , ***[end_of_function](https://linux.die.net/man/3/end_of_function)** (3)* , ***[end_of_main](https://linux.die.net/man/3/end_of_main)** (3)* , ***[lock_function](https://linux.die.net/man/3/lock_function)** (3)* , ***[lock_variable](https://linux.die.net/man/3/lock_variable)** (3)* , ***[palette](https://linux.die.net/man/3/palette)** (3)* , ***[screen_h](https://linux.die.net/man/3/screen_h)** (3)* , ***[screen_w](https://linux.die.net/man/3/screen_w)** (3)* , ***[acquire_bitmap](https://linux.die.net/man/3/acquire_bitmap)** (3)* , ***[acquire_screen](https://linux.die.net/man/3/acquire_screen)** (3)* , ***[allegro_error](https://linux.die.net/man/3/allegro_error)** (3)* , ***[allegro_exit](https://linux.die.net/man/3/allegro_exit)** (3)* , ***[allegro_init](https://linux.die.net/man/3/allegro_init)** (3)* , ***[allegro_message](https://linux.die.net/man/3/allegro_message)** (3)* , ***[bitmap_color_depth](https://linux.die.net/man/3/bitmap_color_depth)** (3)* , ***[blit](https://linux.die.net/man/3/blit)** (3)* , ***[clear_to_color](https://linux.die.net/man/3/clear_to_color)** (3)* , ***[create_sub_bitmap](https://linux.die.net/man/3/create_sub_bitmap)** (3)* , ***[desktop_palette](https://linux.die.net/man/3/desktop_palette)** (3)* , ***[destroy_bitmap](https://linux.die.net/man/3/destroy_bitmap)** (3)* , ***[font](https://linux.die.net/man/3/font)** (3)* , ***[get_display_switch_mode](https://linux.die.net/man/3/get_display_switch_mode)** (3)* , ***[gfx_mode_select_ex](https://linux.die.net/man/3/gfx_mode_select_ex)** (3)* , ***[install_int](https://linux.die.net/man/3/install_int)** (3)* , ***[install_keyboard](https://linux.die.net/man/3/install_keyboard)** (3)* , ***[install_mouse](https://linux.die.net/man/3/install_mouse)** (3)* , ***[install_timer](https://linux.die.net/man/3/install_timer)** (3)* , ***[keypressed](https://linux.die.net/man/3/keypressed)** (3)* , ***[makecol](https://linux.die.net/man/3/makecol)** (3)* , ***[palette_color](https://linux.die.net/man/3/palette_color)** (3)* , ***[putpixel](https://linux.die.net/man/3/putpixel)** (3)* , ***[readkey](https://linux.die.net/man/3/readkey)** (3)* , ***[rectfill](https://linux.die.net/man/3/rectfill)** (3)* , ***[release_bitmap](https://linux.die.net/man/3/release_bitmap)** (3)* , ***[release_screen](https://linux.die.net/man/3/release_screen)** (3)* , ***[screen](https://linux.die.net/man/3/screen)** (3)* , ***[set_color_depth](https://linux.die.net/man/3/set_color_depth)** (3)* , ***[set_display_switch_callback](https://linux.die.net/man/3/set_display_switch_callback)** (3)* , ***[set_display_switch_mode](https://linux.die.net/man/3/set_display_switch_mode)** (3)* , ***[set_gfx_mode](https://linux.die.net/man/3/set_gfx_mode)** (3)* , ***[set_palette](https://linux.die.net/man/3/set_palette)** (3)* , ***[textout_centre_ex](https://linux.die.net/man/3/textout_centre_ex)** (3)* , ***[textprintf_centre_ex](https://linux.die.net/man/3/textprintf_centre_ex)** (3)*
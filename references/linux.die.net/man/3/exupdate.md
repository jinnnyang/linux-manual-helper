---
title: exupdate(3) - Linux man page
source: "https://linux.die.net/man/3/exupdate"
---

# exupdate(3) - Linux man page

## Name

exupdate - Supporting different screen update methods in a single program. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**Example exupdate**

## Description

This program demonstrates how to support double buffering, page flipping, and triple buffering as options within a single program, and how to make things run at a constant rate no matter what the speed of your computer. You have to use this example from the commandline to specify as first parameter a number which represents the type of video update you want: 1 for double buffering with memory bitmaps, 2 for page flipping, 3 for triple buffering and 4 for double buffering with system bitmaps. After this, a dialog allows you to select a screen resolution and finally you will see a kaleidoscopic animation, along with a frames per second counter on the top left of the screen.

## See Also

***[bitmap](https://linux.die.net/man/3/bitmap)** (3)* , ***[end_of_function](https://linux.die.net/man/3/end_of_function)** (3)* , ***[end_of_main](https://linux.die.net/man/3/end_of_main)** (3)* , ***[lock_function](https://linux.die.net/man/3/lock_function)** (3)* , ***[lock_variable](https://linux.die.net/man/3/lock_variable)** (3)* , ***[palette](https://linux.die.net/man/3/palette)** (3)* , ***[screen_h](https://linux.die.net/man/3/screen_h)** (3)* , ***[screen_w](https://linux.die.net/man/3/screen_w)** (3)* , ***[acquire_bitmap](https://linux.die.net/man/3/acquire_bitmap)** (3)* , ***[allegro_error](https://linux.die.net/man/3/allegro_error)** (3)* , ***[allegro_init](https://linux.die.net/man/3/allegro_init)** (3)* , ***[allegro_message](https://linux.die.net/man/3/allegro_message)** (3)* , ***[bitmap_color_depth](https://linux.die.net/man/3/bitmap_color_depth)** (3)* , ***[blit](https://linux.die.net/man/3/blit)** (3)* , ***[clear_bitmap](https://linux.die.net/man/3/clear_bitmap)** (3)* , ***[create_bitmap](https://linux.die.net/man/3/create_bitmap)** (3)* , ***[create_system_bitmap](https://linux.die.net/man/3/create_system_bitmap)** (3)* , ***[create_video_bitmap](https://linux.die.net/man/3/create_video_bitmap)** (3)* , ***[desktop_palette](https://linux.die.net/man/3/desktop_palette)** (3)* , ***[destroy_bitmap](https://linux.die.net/man/3/destroy_bitmap)** (3)* , ***[enable_triple_buffer](https://linux.die.net/man/3/enable_triple_buffer)** (3)* , ***[fixcos](https://linux.die.net/man/3/fixcos)** (3)* , ***[fixed](https://linux.die.net/man/3/fixed)** (3)* , ***[fixmul](https://linux.die.net/man/3/fixmul)** (3)* , ***[fixsin](https://linux.die.net/man/3/fixsin)** (3)* , ***[fixtoi](https://linux.die.net/man/3/fixtoi)** (3)* , ***[font](https://linux.die.net/man/3/font)** (3)* , ***[ftofix](https://linux.die.net/man/3/ftofix)** (3)* , ***[generate_332_palette](https://linux.die.net/man/3/generate_332_palette)** (3)* , ***[gfx_capabilities](https://linux.die.net/man/3/gfx_capabilities)** (3)* , ***[gfx_mode_select_ex](https://linux.die.net/man/3/gfx_mode_select_ex)** (3)* , ***[install_int_ex](https://linux.die.net/man/3/install_int_ex)** (3)* , ***[install_keyboard](https://linux.die.net/man/3/install_keyboard)** (3)* , ***[install_mouse](https://linux.die.net/man/3/install_mouse)** (3)* , ***[install_timer](https://linux.die.net/man/3/install_timer)** (3)* , ***[keypressed](https://linux.die.net/man/3/keypressed)** (3)* , ***[line](https://linux.die.net/man/3/line)** (3)* , ***[makecol](https://linux.die.net/man/3/makecol)** (3)* , ***[poll_scroll](https://linux.die.net/man/3/poll_scroll)** (3)* , ***[release_bitmap](https://linux.die.net/man/3/release_bitmap)** (3)* , ***[request_video_bitmap](https://linux.die.net/man/3/request_video_bitmap)** (3)* , ***[screen](https://linux.die.net/man/3/screen)** (3)* , ***[set_color_depth](https://linux.die.net/man/3/set_color_depth)** (3)* , ***[set_gfx_mode](https://linux.die.net/man/3/set_gfx_mode)** (3)* , ***[set_palette](https://linux.die.net/man/3/set_palette)** (3)* , ***[show_video_bitmap](https://linux.die.net/man/3/show_video_bitmap)** (3)* , ***[textout_ex](https://linux.die.net/man/3/textout_ex)** (3)* , ***[textprintf_ex](https://linux.die.net/man/3/textprintf_ex)** (3)* , ***[triangle](https://linux.die.net/man/3/triangle)** (3)* , ***[vsync](https://linux.die.net/man/3/vsync)** (3)* , ***[xor_mode](https://linux.die.net/man/3/xor_mode)** (3)*
---
title: exsprite(3) - Linux man page
source: "https://linux.die.net/man/3/exsprite"
---

# exsprite(3) - Linux man page

## Name

exsprite - Datafiles access and sprite animation. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**Example exsprite**

## Description

This example demonstrates how to use datafiles, various sprite drawing routines and flicker-free animation.

Why is the animate() routine coded in that way? As you probably know, VIDEO RAM is much slower than "normal" RAM, so it's advisable to reduce VRAM blits to a minimum. Drawing sprite on the screen (meaning in VRAM) and then clearing a background for it is not very fast. This example uses a different method which is much faster, but require a bit more memory.

First the buffer is cleared (it's a normal BITMAP), then the sprite is drawn on it, and when the drawing is finished this buffer is copied directly to the screen. So the end result is that there is a single VRAM blit instead of blitting/clearing the background and drawing a sprite on it. It's a good method even when you have to restore the background. And of course, it completely removes any flickering effect.

When one uses a big (ie. 800x600 background) and draws something on it, it's wise to use a copy of background somewhere in memory and restore background using this "virtual background". When blitting from VRAM in SVGA modes, it's probably, that drawing routines have to switch banks on video card. I think, I don't have to remind how slow is it.

Note that on modern systems, the above isn't true anymore, and you usually get the best performance by caching all your animations in video ram and doing only VRAM->VRAM blits, so there is no more RAM->VRAM transfer at all anymore. And usually, such transfers can run in parallel on the graphics card's processor as well, costing virtually no main cpu time at all. See the exaccel example for an example of this.

## See Also

***[bitmap](https://linux.die.net/man/3/bitmap)** (3)* , ***[datafile](https://linux.die.net/man/3/datafile)** (3)* , ***[end_of_function](https://linux.die.net/man/3/end_of_function)** (3)* , ***[end_of_main](https://linux.die.net/man/3/end_of_main)** (3)* , ***[lock_function](https://linux.die.net/man/3/lock_function)** (3)* , ***[lock_variable](https://linux.die.net/man/3/lock_variable)** (3)* , ***[screen_h](https://linux.die.net/man/3/screen_h)** (3)* , ***[screen_w](https://linux.die.net/man/3/screen_w)** (3)* , ***[allegro_error](https://linux.die.net/man/3/allegro_error)** (3)* , ***[allegro_init](https://linux.die.net/man/3/allegro_init)** (3)* , ***[allegro_message](https://linux.die.net/man/3/allegro_message)** (3)* , ***[blit](https://linux.die.net/man/3/blit)** (3)* , ***[circle](https://linux.die.net/man/3/circle)** (3)* , ***[clear_bitmap](https://linux.die.net/man/3/clear_bitmap)** (3)* , ***[clear_keybuf](https://linux.die.net/man/3/clear_keybuf)** (3)* , ***[create_bitmap](https://linux.die.net/man/3/create_bitmap)** (3)* , ***[destroy_bitmap](https://linux.die.net/man/3/destroy_bitmap)** (3)* , ***[draw_sprite](https://linux.die.net/man/3/draw_sprite)** (3)* , ***[draw_sprite_h_flip](https://linux.die.net/man/3/draw_sprite_h_flip)** (3)* , ***[draw_sprite_v_flip](https://linux.die.net/man/3/draw_sprite_v_flip)** (3)* , ***[draw_sprite_vh_flip](https://linux.die.net/man/3/draw_sprite_vh_flip)** (3)* , ***[fixed](https://linux.die.net/man/3/fixed)** (3)* , ***[font](https://linux.die.net/man/3/font)** (3)* , ***[hline](https://linux.die.net/man/3/hline)** (3)* , ***[install_int_ex](https://linux.die.net/man/3/install_int_ex)** (3)* , ***[install_keyboard](https://linux.die.net/man/3/install_keyboard)** (3)* , ***[install_sound](https://linux.die.net/man/3/install_sound)** (3)* , ***[install_timer](https://linux.die.net/man/3/install_timer)** (3)* , ***[itofix](https://linux.die.net/man/3/itofix)** (3)* , ***[key](https://linux.die.net/man/3/key)** (3)* , ***[keypressed](https://linux.die.net/man/3/keypressed)** (3)* , ***[load_datafile](https://linux.die.net/man/3/load_datafile)** (3)* , ***[makecol](https://linux.die.net/man/3/makecol)** (3)* , ***[palette_color](https://linux.die.net/man/3/palette_color)** (3)* , ***[pivot_sprite](https://linux.die.net/man/3/pivot_sprite)** (3)* , ***[pivot_sprite_v_flip](https://linux.die.net/man/3/pivot_sprite_v_flip)** (3)* , ***[play_sample](https://linux.die.net/man/3/play_sample)** (3)* , ***[rectfill](https://linux.die.net/man/3/rectfill)** (3)* , ***[replace_filename](https://linux.die.net/man/3/replace_filename)** (3)* , ***[rest](https://linux.die.net/man/3/rest)** (3)* , ***[screen](https://linux.die.net/man/3/screen)** (3)* , ***[set_gfx_mode](https://linux.die.net/man/3/set_gfx_mode)** (3)* , ***[set_palette](https://linux.die.net/man/3/set_palette)** (3)* , ***[text_height](https://linux.die.net/man/3/text_height)** (3)* , ***[textout_centre_ex](https://linux.die.net/man/3/textout_centre_ex)** (3)* , ***[unload_datafile](https://linux.die.net/man/3/unload_datafile)** (3)* , ***[vsync](https://linux.die.net/man/3/vsync)** (3)*

## Referenced By

**[rotate_sprite](https://linux.die.net/man/3/rotate_sprite)** (3), **[rotate_sprite_v_flip](https://linux.die.net/man/3/rotate_sprite_v_flip)** (3)
---
title: show_mouse(3) - Linux man page
source: "https://linux.die.net/man/3/show_mouse"
---

# show_mouse(3) - Linux man page

## Name

show_mouse - Tells Allegro to display a mouse pointer on the screen.

## Synopsis

**#include <allegro.h>**

**void show_mouse(BITMAP *bmp);**

## Description

Tells Allegro to display a mouse pointer on the screen. This will only work if the timer module has been installed. The mouse pointer will be drawn onto the specified bitmap, which should normally be 'screen' (see later for information about bitmaps). To hide the mouse pointer, call show_mouse(NULL).

Warning: if you draw anything onto the screen while the pointer is visible, a mouse movement interrupt could occur in the middle of your drawing operation. If this happens the mouse buffering and graphics drawing code will get confused and will leave 'mouse droppings' all over the screen. To prevent this, you must make sure you turn off the mouse pointer whenever you draw onto the screen. This is not needed if you are using a hardware cursor.

Note: you must not be showing a mouse pointer on a bitmap at the time that the bitmap is destroyed with destroy_bitmap(), e.g. call show_mouse(NULL); before destroying the bitmap. This does not apply to 'screen' since you never destroy 'screen' with destroy_bitmap().

## See Also

***[install_mouse](https://linux.die.net/man/3/install_mouse)** (3)* , ***[install_timer](https://linux.die.net/man/3/install_timer)** (3)* , ***[set_mouse_sprite](https://linux.die.net/man/3/set_mouse_sprite)** (3)* , ***[scare_mouse](https://linux.die.net/man/3/scare_mouse)** (3)* , ***[freeze_mouse_flag](https://linux.die.net/man/3/freeze_mouse_flag)** (3)* , ***[show_os_cursor](https://linux.die.net/man/3/show_os_cursor)** (3)* , ***[exmouse](https://linux.die.net/man/3/exmouse)** (3)* , ***[expal](https://linux.die.net/man/3/expal)** (3)* , ***[exshade](https://linux.die.net/man/3/exshade)** (3)* , ***[exspline](https://linux.die.net/man/3/exspline)** (3)* , ***[exsyscur](https://linux.die.net/man/3/exsyscur)** (3)*

## Referenced By

**[destroy_bitmap](https://linux.die.net/man/3/destroy_bitmap)** (3), **[disable_hardware_cursor](https://linux.die.net/man/3/disable_hardware_cursor)** (3), **[enable_hardware_cursor](https://linux.die.net/man/3/enable_hardware_cursor)** (3), **[gfx_capabilities](https://linux.die.net/man/3/gfx_capabilities)** (3), **[scare_mouse_area](https://linux.die.net/man/3/scare_mouse_area)** (3), **[select_mouse_cursor](https://linux.die.net/man/3/select_mouse_cursor)** (3), **[set_mouse_cursor_bitmap](https://linux.die.net/man/3/set_mouse_cursor_bitmap)** (3)
---
title: mouse_y_focus(3) - Linux man page
source: "https://linux.die.net/man/3/mouse_y_focus"
---

# mouse_y_focus(3) - Linux man page

## Name

mouse_sprite, mouse_x_focus, mouse_y_focus - Global variable with the mouse sprite and focus point. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**extern BITMAP *mouse_sprite;**

**extern int mouse_x_focus;**

**extern int mouse_y_focus;**

## Description

Global variables containing the current mouse sprite and the focus point. These are read-only, and only to be modified using the set_mouse_sprite() and set_mouse_sprite_focus() functions.

## See Also

***[set_mouse_sprite](https://linux.die.net/man/3/set_mouse_sprite)** (3)* , ***[set_mouse_sprite_focus](https://linux.die.net/man/3/set_mouse_sprite_focus)** (3)*
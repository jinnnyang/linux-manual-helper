---
title: gfx_mode_select_ex(3) - Linux man page
source: "https://linux.die.net/man/3/gfx_mode_select_ex"
---

# gfx_mode_select_ex(3) - Linux man page

## Name

gfx_mode_select_ex - Extended version of the graphics mode selection dialog. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int gfx_mode_select_ex(int *card, int *w, int *h, int *color_depth);**

## Description

Extended version of the graphics mode selection dialog, which allows the user to select the color depth as well as the resolution and hardware driver.

This version of the function reads the initial values from the parameters when it activates so you can specify the default values. In fact, you should be sure not to pass in uninitialised values.

## See Also

***[gfx_mode_select](https://linux.die.net/man/3/gfx_mode_select)** (3)* , ***[gfx_mode_select_filter](https://linux.die.net/man/3/gfx_mode_select_filter)** (3)* , ***[set_color_depth](https://linux.die.net/man/3/set_color_depth)** (3)* , ***[set_gfx_mode](https://linux.die.net/man/3/set_gfx_mode)** (3)* , ***[gui_fg_color](https://linux.die.net/man/3/gui_fg_color)** (3)* , ***[ex3d](https://linux.die.net/man/3/ex3d)** (3)* , ***[exscn3d](https://linux.die.net/man/3/exscn3d)** (3)* , ***[exswitch](https://linux.die.net/man/3/exswitch)** (3)* , ***[exupdate](https://linux.die.net/man/3/exupdate)** (3)* , ***[exzbuf](https://linux.die.net/man/3/exzbuf)** (3)*
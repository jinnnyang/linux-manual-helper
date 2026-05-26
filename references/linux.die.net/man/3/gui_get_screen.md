---
title: gui_get_screen(3) - Linux man page
source: "https://linux.die.net/man/3/gui_get_screen"
---

# gui_get_screen(3) - Linux man page

## Name

gui_get_screen - Returns the bitmap surface GUI routines draw to. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**BITMAP *gui_get_screen(void);**

## Description

This function returns the current bitmap surface the GUI routines will use for drawing. Note that this function will return screen if you have called gui_set_screen(NULL) previously, and will never return NULL.

## See Also

***[gui_set_screen](https://linux.die.net/man/3/gui_set_screen)** (3)*
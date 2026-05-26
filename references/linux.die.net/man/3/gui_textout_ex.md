---
title: gui_textout_ex(3) - Linux man page
source: "https://linux.die.net/man/3/gui_textout_ex"
---

# gui_textout_ex(3) - Linux man page

## Name

gui_textout_ex - Draws a text string onto the screen with keyboard shortcut underbars. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int gui_textout_ex(BITMAP *bmp, const char *s, int x, y, color, bg, centre);**

## Description

Helper function for use by the GUI routines. Draws a text string onto the screen, interpreting the '&' character as an underbar for displaying keyboard shortcuts. Returns the width of the output string in pixels.

## See Also

***[gui_strlen](https://linux.die.net/man/3/gui_strlen)** (3)*
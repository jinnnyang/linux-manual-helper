---
title: gui_strlen(3) - Linux man page
source: "https://linux.die.net/man/3/gui_strlen"
---

# gui_strlen(3) - Linux man page

## Name

gui_strlen - Returns the length of a string in pixels. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int gui_strlen(const char *s);**

## Description

Helper function for use by the GUI routines. Returns the length of a string in pixels, ignoring '&' characters.

## See Also

***[gui_textout_ex](https://linux.die.net/man/3/gui_textout_ex)** (3)*
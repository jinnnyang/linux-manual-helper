---
title: gfx_mode_select(3) - Linux man page
source: "https://linux.die.net/man/3/gfx_mode_select"
---

# gfx_mode_select(3) - Linux man page

## Name

gfx_mode_select - Displays the Allegro graphics mode selection dialog.

## Synopsis

**#include <allegro.h>**

**int gfx_mode_select(int *card, int *w, int *h);**

## Description

Displays the Allegro graphics mode selection dialog, which allows the user to select a screen mode and graphics card. Stores the selection in the three variables, and returns zero if it was closed with the Cancel button or non-zero if it was OK'd.

The initial values of card, w, h are not used.

## See Also

***[gfx_mode_select_ex](https://linux.die.net/man/3/gfx_mode_select_ex)** (3)* , ***[gfx_mode_select_filter](https://linux.die.net/man/3/gfx_mode_select_filter)** (3)* , ***[set_gfx_mode](https://linux.die.net/man/3/set_gfx_mode)** (3)* , ***[gui_fg_color](https://linux.die.net/man/3/gui_fg_color)** (3)*

## Referenced By

**[gui_text_list_proc](https://linux.die.net/man/3/gui_text_list_proc)** (3)
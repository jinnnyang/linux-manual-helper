---
title: gui_fg_color(3) - Linux man page
source: "https://linux.die.net/man/3/gui_fg_color"
---

# gui_fg_color(3) - Linux man page

## Name

gui_fg_color, gui_bg_color - The foreground and background colors for the standard dialogs. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**extern int gui_fg_color;**

**extern int gui_bg_color;**

## Description

The foreground and background colors for the standard dialogs (alerts, menus, and the file selector). They default to 255 and 0.

## See Also

***[gui_mg_color](https://linux.die.net/man/3/gui_mg_color)** (3)* , ***[set_dialog_color](https://linux.die.net/man/3/set_dialog_color)** (3)* , ***[exgui](https://linux.die.net/man/3/exgui)** (3)*

## Referenced By

**[alert](https://linux.die.net/man/3/alert)** (3), **[alert3](https://linux.die.net/man/3/alert3)** (3), **[file_select_ex](https://linux.die.net/man/3/file_select_ex)** (3), **[gfx_mode_select](https://linux.die.net/man/3/gfx_mode_select)** (3), **[gfx_mode_select_ex](https://linux.die.net/man/3/gfx_mode_select_ex)** (3), **[gfx_mode_select_filter](https://linux.die.net/man/3/gfx_mode_select_filter)** (3), **[gui_text_list_proc](https://linux.die.net/man/3/gui_text_list_proc)** (3)
---
title: do_menu(3) - Linux man page
source: "https://linux.die.net/man/3/do_menu"
---

# do_menu(3) - Linux man page

## Name

do_menu - Displays an animates a popup menu. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int do_menu(MENU *menu, int x, int y);**

## Description

Displays and animates a popup menu at the specified screen coordinates (these will be adjusted if the menu does not entirely fit on the screen). Returns the index of the menu item that was selected, or -1 if the menu was cancelled. Note that the return value cannot indicate selection from child menus, so you will have to use the callback functions if you want multi-level menus.

## See Also

***[d_menu_proc](https://linux.die.net/man/3/d_menu_proc)** (3)* , ***[active_menu](https://linux.die.net/man/3/active_menu)** (3)* , ***[gui_menu_draw_menu](https://linux.die.net/man/3/gui_menu_draw_menu)** (3)* , ***[update_menu](https://linux.die.net/man/3/update_menu)** (3)*

## Referenced By

**[init_menu](https://linux.die.net/man/3/init_menu)** (3), **[menu](https://linux.die.net/man/3/menu)** (3)
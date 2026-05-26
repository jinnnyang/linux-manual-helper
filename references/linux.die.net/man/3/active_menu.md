---
title: active_menu(3) - Linux man page
source: "https://linux.die.net/man/3/active_menu"
---

# active_menu(3) - Linux man page

## Name

active_menu - Global pointer to the most recent activated menu. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**extern MENU *active_menu;**

## Description

When a menu callback procedure is triggered, this will be set to the menu item that was selected, so your routine can determine where it was called from.

## See Also

, ***[exgui](https://linux.die.net/man/3/exgui)** (3)*

## Referenced By

**[d_menu_proc](https://linux.die.net/man/3/d_menu_proc)** (3), **[do_menu](https://linux.die.net/man/3/do_menu)** (3)
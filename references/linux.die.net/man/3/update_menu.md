---
title: update_menu(3) - Linux man page
source: "https://linux.die.net/man/3/update_menu"
---

# update_menu(3) - Linux man page

## Name

update_menu - Low level function to update a menu player. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int update_menu(MENU_PLAYER *player);**

## Description

Updates the status of a menu object returned by init_menu(). Returns TRUE if the menu is still active, or FALSE if it has terminated. Upon a return value of FALSE, it is up to you to call shutdown_menu() or to continue execution.

## See Also

***[init_menu](https://linux.die.net/man/3/init_menu)** (3)* , ***[shutdown_menu](https://linux.die.net/man/3/shutdown_menu)** (3)* , ***[do_menu](https://linux.die.net/man/3/do_menu)** (3)*

## Referenced By

**[menu_player](https://linux.die.net/man/3/menu_player)** (3)
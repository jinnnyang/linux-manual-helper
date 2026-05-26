---
title: init_menu(3) - Linux man page
source: "https://linux.die.net/man/3/init_menu"
---

# init_menu(3) - Linux man page

## Name

init_menu - Low level initialisation of a menu. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**MENU_PLAYER *init_menu(MENU *menu, int x, int y);**

## Description

This function provides lower level access to the same functionality as do_menu(), but allows you to combine a popup menu with your own program control structures. It initialises a menu, returning a pointer to a menu player object that can be used with update_menu() and shutdown_menu(). With these functions, you could implement your own version of do_menu() with the lines:

```
MENU_PLAYER *player = init_menu(menu, x, y);

while (update_menu(player))
   ;

return shutdown_menu(player);
```

## See Also

***[update_menu](https://linux.die.net/man/3/update_menu)** (3)* , ***[shutdown_menu](https://linux.die.net/man/3/shutdown_menu)** (3)* , ***[do_menu](https://linux.die.net/man/3/do_menu)** (3)*

## Referenced By

**[menu_player](https://linux.die.net/man/3/menu_player)** (3)
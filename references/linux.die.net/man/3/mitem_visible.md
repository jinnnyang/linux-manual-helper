---
title: "mitem_visible(3): check visibility of menu item - Linux man page"
source: "https://linux.die.net/man/3/mitem_visible"
---

# mitem_visible(3) - Linux man page

## Name

**mitem_visible** - check visibility of a menu item

## Synopsis

**#include <menu.h>**  
bool item_visible(const ITEM *item);

## Description

A menu item is visible when it is in the portion of a posted menu that is mapped onto the screen (if the menu is scrollable, in particular, this portion will be smaller than the whole menu).

## See Also

**curses** (3X), **menu** (3X).

## Notes

The header file **<menu.h>** automatically includes the header file **<curses.h>** .

## Portability

These routines emulate the System V menu library. They were not supported on Version 7 or BSD versions.

## Authors

Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.
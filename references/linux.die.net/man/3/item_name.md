---
title: "item_name(3): menu item name/description fields - Linux man page"
source: "https://linux.die.net/man/3/item_name"
---

# item_name(3) - Linux man page

## Name

**mitem_name** - get menu item name and description fields

## Synopsis

**#include <menu.h>**  
const char *item_name(const ITEM *item);  
const char *item_description(const ITEM *item);

## Description

The function **item_name** returns the name part of the given item.  
The function **item_description** returns the description part of the given item.

## Return Value

These routines return a pointer (which may be **NULL** ). They do not set errno.

## See Also

**curses** (3X), **menu** (3X).

## Notes

The header file **<menu.h>** automatically includes the header file **<curses.h>** .

## Portability

These routines emulate the System V menu library. They were not supported on Version 7 or BSD versions.

## Authors

Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.
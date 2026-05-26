---
title: set_item_userptr(3) - Linux man page
source: "https://linux.die.net/man/3/set_item_userptr"
---

# set_item_userptr(3) - Linux man page

## Name

**mitem_userptr** - associate application data with a menu item

## Synopsis

**#include <menu.h>**  
int set_item_userptr(ITEM *item, void *userptr);  
void *item_userptr(const ITEM *item);

## Description

Every menu item has a field that can be used to hold application-specific data (that is, the menu-driver code leaves it alone). These functions get and set that field.

## Return Value

The function **item_userptr** returns a pointer (possibly **NULL** ). It does not set errno.

The **set_item_userptr** always returns **E_OK** (success).

## See Also

**curses** (3X), **menu** (3X).

## Notes

The header file **<menu.h>** automatically includes the header file **<curses.h>** .

## Portability

These routines emulate the System V menu library. They were not supported on Version 7 or BSD versions.

The user pointer is a void pointer. We chose not to leave it as a char pointer for SVr4 compatibility.

## Authors

Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.
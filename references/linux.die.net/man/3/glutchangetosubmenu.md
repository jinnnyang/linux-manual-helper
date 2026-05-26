---
title: glutchangetosubmenu(3) - Linux man page
source: "https://linux.die.net/man/3/glutchangetosubmenu"
---

# glutchangetosubmenu(3) - Linux man page

## Name

**glutChangeToSubMenu** - Replace a menu entry with a submenu.

## Library

OpenGLUT - menus

## Synopsis

**#include <openglut.h>**

*void*

**glutChangeToSubMenu** ( *int item* , *const char *label* , *int subMenuID* );

: 
  ## Parameters

*item* Integer position down the list

*label* Submenu item text

*subMenuID* Submenu identifier

## Description

Walks the list of the menu items and replaces the numbered **item** in the list with the given submenu.

## See Also

**[glutaddmenuentry](https://linux.die.net/man/3/glutaddmenuentry)** (3) **[glutaddsubmenu](https://linux.die.net/man/3/glutaddsubmenu)** (3) **[glutchangetomenuentry](https://linux.die.net/man/3/glutchangetomenuentry)** (3) **[glutremovemenuitem](https://linux.die.net/man/3/glutremovemenuitem)** (3)

BSD Epoch BSD
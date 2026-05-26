---
title: "glutcreatemenu(3): Create new menu - Linux man page"
source: "https://linux.die.net/man/3/glutcreatemenu"
---

# glutcreatemenu(3) - Linux man page

## Name

**glutCreateMenu** - Create a new menu.

## Library

OpenGLUT - menus

## Synopsis

**#include <openglut.h>**

*int*

**glutCreateMenu** ( *void( *callback )( int value )* );

: 
  ## Parameters

*callback* Client hook for the new menu.

## Description

Create a menu with a callback bound to **callback,** and return the menu's integer id.

When the user makes a selection from this menu, **callback** is invoked with the parameter **value,** which comes from the ( **label, value)** pair that is defined with glutAddMenuEntry().

## See Also

**[glutaddmenuentry](https://linux.die.net/man/3/glutaddmenuentry)** (3) **[glutaddsubmenu](https://linux.die.net/man/3/glutaddsubmenu)** (3) **[glutdestroymenu](https://linux.die.net/man/3/glutdestroymenu)** (3)

BSD Epoch BSD

## Referenced By

**[glutattachmenu](https://linux.die.net/man/3/glutattachmenu)** (3), **[glutdetachmenu](https://linux.die.net/man/3/glutdetachmenu)** (3), **[glutmenudestroyfunc](https://linux.die.net/man/3/glutmenudestroyfunc)** (3)
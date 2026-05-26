---
title: "glutdestroymenu(3): Destroy menu - Linux man page"
source: "https://linux.die.net/man/3/glutdestroymenu"
---

# glutdestroymenu(3) - Linux man page

## Name

**glutDestroyMenu** - Destroy a menu.

## Library

OpenGLUT - menus

## Synopsis

**#include <openglut.h>**

*void*

**glutDestroyMenu** ( *int menuID* );

: 
  ## Parameters

*menuID* The menu to destroy.

## Description

Destroys a given menu object by its ID.

## See Also

**[glutcreatemenu](https://linux.die.net/man/3/glutcreatemenu)** (3)

BSD Epoch BSD

## Referenced By

**[glutdetachmenu](https://linux.die.net/man/3/glutdetachmenu)** (3), **[glutmenudestroyfunc](https://linux.die.net/man/3/glutmenudestroyfunc)** (3)
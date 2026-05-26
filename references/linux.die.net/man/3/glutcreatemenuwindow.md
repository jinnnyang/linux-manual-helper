---
title: glutcreatemenuwindow(3) - Linux man page
source: "https://linux.die.net/man/3/glutcreatemenuwindow"
---

# glutcreatemenuwindow(3) - Linux man page

## Name

**glutCreateMenuWindow** - Create a client-controlled menu window.

## Library

OpenGLUT - experimental

## Synopsis

**#include <openglut.h>**

*int*

**glutCreateMenuWindow** ( *int parentID* , *int x* , *int y* , *int w* , *int h* );

: 
  ## Parameters

*parentID* Parent window identifier.

*x* Horizontal coordinate on the screen.

*y* Vertical coordinate on the screen.

*w* Width of the new window.

*h* Height of the new window.

## Description

This is a highly experimental function. It creates a menu-like window, of requested dimensions, and at a position relative to your current window.

The documentation for this function is currently the OpenGLUT Menu Window proposal. Variance from that proposal may generally be explained by the fact that this feature is highly experimental. It may also be explained by the fact that the implementation may simply be incomplete.

## Caveats

Did you notice that this feature is highly experimental?

## See Also

**[glutcreatewindow](https://linux.die.net/man/3/glutcreatewindow)** (3) **[glutcreatesubwindow](https://linux.die.net/man/3/glutcreatesubwindow)** (3) **[glutdestroywindow](https://linux.die.net/man/3/glutdestroywindow)** (3) **[glutkeyboardfunc](https://linux.die.net/man/3/glutkeyboardfunc)** (3) **[glutkeyboardupfunc](https://linux.die.net/man/3/glutkeyboardupfunc)** (3) **[glutspecialfunc](https://linux.die.net/man/3/glutspecialfunc)** (3) **[glutspecialupfunc](https://linux.die.net/man/3/glutspecialupfunc)** (3) **[glutmotionfunc](https://linux.die.net/man/3/glutmotionfunc)** (3) **[glutpassivemotionfunc](https://linux.die.net/man/3/glutpassivemotionfunc)** (3) **[glutmousefunc](https://linux.die.net/man/3/glutmousefunc)** (3) **[glutmousewheelfunc](https://linux.die.net/man/3/glutmousewheelfunc)** (3)

BSD Epoch BSD

## Referenced By

**[glutinitdisplaymode](https://linux.die.net/man/3/glutinitdisplaymode)** (3)
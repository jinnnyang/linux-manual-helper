---
title: "gluthidewindow(3): Make current window hidden - Linux man page"
source: "https://linux.die.net/man/3/gluthidewindow"
---

# gluthidewindow(3) - Linux man page

## Name

**glutHideWindow** - Make the current window hidden

## Library

OpenGLUT - window

## Synopsis

**#include <openglut.h>**

*void*

**glutHideWindow** ( *void* );

: 
  ## Description

Even if a window is ''open'', it need not be visible. It may be convenient to hide a window rather than to close it, if you want to re-display the window at the same location and size, later. Redefining all of the OpenGLUT features of a window and adding its window id to your tracking when re-opening a window may also be bothersome. So, rather than destroying it, you can simply ask for it to be hidden.

## See Also

**[glutshowwindow](https://linux.die.net/man/3/glutshowwindow)** (3)

BSD Epoch BSD

## Referenced By

**[gluticonifywindow](https://linux.die.net/man/3/gluticonifywindow)** (3)
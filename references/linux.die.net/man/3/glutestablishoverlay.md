---
title: "glutestablishoverlay(3): Creates overlay - Linux man page"
source: "https://linux.die.net/man/3/glutestablishoverlay"
---

# glutestablishoverlay(3) - Linux man page

## Name

**glutEstablishOverlay** - Creates an overlay.

## Library

OpenGLUT - overlays

## Synopsis

**#include <openglut.h>**

*void*

**glutEstablishOverlay** ( *void* );

: 
  ## Description

Creates an overlay associated with the current window .

## Caveats

Unimplemented.

Old GLUT would terminate the program when an overlay was not possible. freeglut ignores the request; OpenGLUT ignores the request as well.

## See Also

**[glutremoveoverlay](https://linux.die.net/man/3/glutremoveoverlay)** (3) **[glutuselayer](https://linux.die.net/man/3/glutuselayer)** (3) **[glutpostoverlayredisplay](https://linux.die.net/man/3/glutpostoverlayredisplay)** (3) **[glutpostwindowoverlayredisplay](https://linux.die.net/man/3/glutpostwindowoverlayredisplay)** (3) **[glutshowoverlay](https://linux.die.net/man/3/glutshowoverlay)** (3) **[gluthideoverlay](https://linux.die.net/man/3/gluthideoverlay)** (3)

BSD Epoch BSD

## Referenced By

**[glutoverlaydisplayfunc](https://linux.die.net/man/3/glutoverlaydisplayfunc)** (3)
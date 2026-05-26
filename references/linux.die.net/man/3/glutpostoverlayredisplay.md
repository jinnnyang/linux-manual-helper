---
title: glutpostoverlayredisplay(3) - Linux man page
source: "https://linux.die.net/man/3/glutpostoverlayredisplay"
---

# glutpostoverlayredisplay(3) - Linux man page

## Name

**glutPostOverlayRedisplay** - Posts a redispaly against the layer for the current window.

## Library

OpenGLUT - overlays

## Synopsis

**#include <openglut.h>**

*void*

**glutPostOverlayRedisplay** ( *void* );

: 
  ## Description

For the current window , tells OpenGLUT that you wish to have your OverlayDisplay callback invoked.

## Caveats

Unimplemented.

## See Also

**[glutestablishoverlay](https://linux.die.net/man/3/glutestablishoverlay)** (3) **[glutremoveoverlay](https://linux.die.net/man/3/glutremoveoverlay)** (3) **[glutuselayer](https://linux.die.net/man/3/glutuselayer)** (3) **[glutpostwindowoverlayredisplay](https://linux.die.net/man/3/glutpostwindowoverlayredisplay)** (3) **[glutshowoverlay](https://linux.die.net/man/3/glutshowoverlay)** (3) **[gluthideoverlay](https://linux.die.net/man/3/gluthideoverlay)** (3) **[glutoverlaydisplayfunc](https://linux.die.net/man/3/glutoverlaydisplayfunc)** (3) **[glutpostredisplay](https://linux.die.net/man/3/glutpostredisplay)** (3)

BSD Epoch BSD

## Referenced By

**[glutpostwindowredisplay](https://linux.die.net/man/3/glutpostwindowredisplay)** (3), **[glutswapbuffers](https://linux.die.net/man/3/glutswapbuffers)** (3)
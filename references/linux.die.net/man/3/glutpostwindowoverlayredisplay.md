---
title: glutpostwindowoverlayredisplay(3) - Linux man page
source: "https://linux.die.net/man/3/glutpostwindowoverlayredisplay"
---

# glutpostwindowoverlayredisplay(3) - Linux man page

## Name

**glutPostWindowOverlayRedisplay** - Posts a redisplay to the indicated window's layer.

## Library

OpenGLUT - overlays

## Synopsis

**#include <openglut.h>**

*void*

**glutPostWindowOverlayRedisplay** ( *int ID* );

: 
  ## Parameters

*ID* A window ID.

## Description

This function lets you post an overlay update to the overlay of any arbitrary window.

## Caveats

Unimplemented.

## See Also

**[glutestablishoverlay](https://linux.die.net/man/3/glutestablishoverlay)** (3) **[glutremoveoverlay](https://linux.die.net/man/3/glutremoveoverlay)** (3) **[glutuselayer](https://linux.die.net/man/3/glutuselayer)** (3) **[glutpostoverlayredisplay](https://linux.die.net/man/3/glutpostoverlayredisplay)** (3) **[glutshowoverlay](https://linux.die.net/man/3/glutshowoverlay)** (3) **[gluthideoverlay](https://linux.die.net/man/3/gluthideoverlay)** (3) **[glutoverlaydisplayfunc](https://linux.die.net/man/3/glutoverlaydisplayfunc)** (3) **[glutpostredisplay](https://linux.die.net/man/3/glutpostredisplay)** (3)

BSD Epoch BSD

## Referenced By

**[glutpostwindowredisplay](https://linux.die.net/man/3/glutpostwindowredisplay)** (3), **[glutswapbuffers](https://linux.die.net/man/3/glutswapbuffers)** (3)
---
title: glutoverlaydisplayfunc(3) - Linux man page
source: "https://linux.die.net/man/3/glutoverlaydisplayfunc"
---

# glutoverlaydisplayfunc(3) - Linux man page

## Name

**glutOverlayDisplayFunc** - Defines the display hook for an overlay.

## Library

OpenGLUT - windowcallback

## Synopsis

**#include <openglut.h>**

*void*

**glutOverlayDisplayFunc** ( *void( *callback )( void )* );

: 
  ## Parameters

*callback* Client hook for overlay redisplay.

## Description

**callback** is invoked by OpenGLUT to refresh an overlay, if OpenGLUT thinks that this is necessary. Generally, very similar to glutDisplayFunc(), save that:

- The redisplay is triggered differently. - OpenGLUT sets the layer for you. - You do not need to have, and can deregister, this callback.

This callback is bound to *both* the current window and the layer .

## Bugs

OpenGLUT does not implement layers at this time.

## See Also

**[glutdisplayfunc](https://linux.die.net/man/3/glutdisplayfunc)** (3) **[glutpostoverlayredisplay](https://linux.die.net/man/3/glutpostoverlayredisplay)** (3) **[glutestablishoverlay](https://linux.die.net/man/3/glutestablishoverlay)** (3) **[glutuselayer](https://linux.die.net/man/3/glutuselayer)** (3)

BSD Epoch BSD

## Referenced By

**[glutpostwindowoverlayredisplay](https://linux.die.net/man/3/glutpostwindowoverlayredisplay)** (3)
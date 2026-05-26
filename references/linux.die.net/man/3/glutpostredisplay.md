---
title: glutpostredisplay(3) - Linux man page
source: "https://linux.die.net/man/3/glutpostredisplay"
---

# glutpostredisplay(3) - Linux man page

## Name

**glutPostRedisplay** - Mark the current window as needing a redisplay.

## Library

OpenGLUT - window

## Synopsis

**#include <openglut.h>**

*void*

**glutPostRedisplay** ( *void* );

: 
  ## Description

Whenever circumstances indicate that your window is in need of being redisplayed, you may call glutPostRedisplay() to tell OpenGLUT that you want to redraw your graphics. Multiple calls to this function may be coalesced by OpenGLUT to avoid excessive invocation of your drawing support.

The ultimate effect of this function is to call your Display callback for the current window .

## See Also

**[glutpostwindowredisplay](https://linux.die.net/man/3/glutpostwindowredisplay)** (3) **[glutpostoverlayredisplay](https://linux.die.net/man/3/glutpostoverlayredisplay)** (3) **[glutpostwindowoverlayredisplay](https://linux.die.net/man/3/glutpostwindowoverlayredisplay)** (3) **[glutswapbuffers](https://linux.die.net/man/3/glutswapbuffers)** (3) **[glutdisplayfunc](https://linux.die.net/man/3/glutdisplayfunc)** (3)

BSD Epoch BSD
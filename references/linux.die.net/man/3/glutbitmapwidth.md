---
title: glutbitmapwidth(3) - Linux man page
source: "https://linux.die.net/man/3/glutbitmapwidth"
---

# glutbitmapwidth(3) - Linux man page

## Name

**glutBitmapWidth** - Return the width of a bitmapped character, in pixels.

## Library

OpenGLUT - bitmapfont

## Synopsis

**#include <openglut.h>**

*int*

**glutBitmapWidth** ( *void *font* , *int character* );

: 
  ## Parameters

*font* A bitmapped font identifier.

*character* A character code.

## Description

Returns the horizontal OpenGL raster position offset for a **character** in a bitmapped **font.**

It is also an upper bound on the width of the bitmapped glyph for **character,** though not all letters will use their full width, especially fixed-width fonts.

Returns 0 if the **character** is out of the inclusive range [0,255] or if the **font** is invalid.

## Caveats

In GLUT, some glyphs could render to the left of the starting position, in some fonts. OpenGLUT's fonts all position all of their glyphs to start at, or to the right of, the initial position.

## See Also

**[glutbitmapcharacter](https://linux.die.net/man/3/glutbitmapcharacter)** (3) **[glutbitmaplength](https://linux.die.net/man/3/glutbitmaplength)** (3) **[glutbitmapheight](https://linux.die.net/man/3/glutbitmapheight)** (3) **[glutstrokewidth](https://linux.die.net/man/3/glutstrokewidth)** (3)

BSD Epoch BSD
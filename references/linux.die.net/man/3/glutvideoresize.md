---
title: "glutvideoresize(3): Undocumented, unimplemented - Linux man page"
source: "https://linux.die.net/man/3/glutvideoresize"
---

# glutvideoresize(3) - Linux man page

## Name

**glutVideoResize** - Undocumented, unimplemented.

## Library

OpenGLUT - videomode

## Synopsis

**#include <openglut.h>**

*void*

**glutVideoResize** ( *int x* , *int y* , *int w* , *int h* );

: 
  ## Parameters

*x* A horizontal position.

*y* A vertical position.

*w* A width.

*h* A height.

## Description

This function is undocumented. This function is unimplemeneted (presently).

This function appears to allow setting the video display rectangle to a sub-rectangle of the hardware buffer. **x** and **y** are apparently the upper left corner, and **w** and **h** are the width and height of the rectangle.

It is not clear what should be done if the values are invalid (negative **x,** for example).

## See Also

**[glutvideoresizeget](https://linux.die.net/man/3/glutvideoresizeget)** (3) **[glutsetupvideoresizing](https://linux.die.net/man/3/glutsetupvideoresizing)** (3) **[glutstopvideoresizing](https://linux.die.net/man/3/glutstopvideoresizing)** (3) **glutVideoResize** (3) **[glutvideopan](https://linux.die.net/man/3/glutvideopan)** (3)

BSD Epoch BSD
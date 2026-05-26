---
title: glutwiresierpinskisponge(3) - Linux man page
source: "https://linux.die.net/man/3/glutwiresierpinskisponge"
---

# glutwiresierpinskisponge(3) - Linux man page

## Name

**glutWireSierpinskiSponge** - Draw a wireframe Spierspinski's sponge.

## Library

OpenGLUT - geometry

## Synopsis

**#include <openglut.h>**

*void*

**glutWireSierpinskiSponge** ( *int num_levels* , *const GLdouble offset[ 3 ]* , *GLdouble scale* );

: 
  ## Parameters

*num_levels* Recursive depth.

*offset* Location vector.

*scale* Relative size.

## Description

This function recursively draws a few levels of Sierpinski's Sponge in wireframe. If **num_levels** is 0, draws 1 tetrahedron. The **offset** is a translation. The **z** axis is normal to the base. The sponge is centered at the origin.

## Caveats

Runtime is exponential in **num_levels** .

## See Also

**[glutsolidsierpinskisponge](https://linux.die.net/man/3/glutsolidsierpinskisponge)** (3)

BSD Epoch BSD
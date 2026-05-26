---
title: "plline3(3): Draw line in 3 space - Linux man page"
source: "https://linux.die.net/man/3/plline3"
---

# plline3(3) - Linux man page

## Name

**plline3** - Draw a line in 3 space

## Synopsis

**plline3** ( *n* , *x* , *y* , *z* )

## Description

Draws line in 3 space defined by *n* points in *x* , *y* , and *z* . You must first set up the viewport, the 2d viewing window (in world coordinates), and the 3d normalized coordinate box. See x18c.c for more info.

Redacted form: **plline3(x, y, z)**

This function is used in example 18.

## Arguments

*n* (PLINT, input)
: Number of points defining line.

*x* (PLFLT *, input)
: Pointer to array with x coordinates of points.

*y* (PLFLT *, input)
: Pointer to array with y coordinates of points.

*z* (PLFLT *, input)
: Pointer to array with z coordinates of points.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
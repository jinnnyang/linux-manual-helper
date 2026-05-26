---
title: "plstripa(3): Add point to stripchart - Linux man page"
source: "https://linux.die.net/man/3/plstripa"
---

# plstripa(3) - Linux man page

## Name

**plstripa** - Add a point to a stripchart

## Synopsis

**plstripa** ( *id* , *p* , *x* , *y* )

## Description

Add a point to a given pen of a given stripchart. There is no need for all pens to have the same number of points or to be equally sampled in the x coordinate. Allocates memory and rescales as necessary.

Redacted form: **plstripa(id, p, x, y)**

This function is used in example 17.

## Arguments

*id* (PLINT, input)
: Identification number (set up in ***plstripc** (3plplot)* ) of the stripchart.

*p* (PLINT, input)
: Pen number (ranges from 0 to 3).

*x* (PLFLT, input)
: X coordinate of point to plot.

*y* (PLFLT, input)
: Y coordinate of point to plot.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
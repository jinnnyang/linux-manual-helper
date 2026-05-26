---
title: plscmap0(3) - Linux man page
source: "https://linux.die.net/man/3/plscmap0"
---

# plscmap0(3) - Linux man page

## Name

**plscmap0** - Set color map0 colors by 8-bit RGB values

## Synopsis

**plscmap0** ( *r* , *g* , *b* , *ncol0* )

## Description

Set color map0 colors using 8-bit RGB values (see the PLplot documentation). This sets the entire color map -- only as many colors as specified will be allocated.

Redacted form: **plscmap0(r, g, b, ncol0)**

This function is used in examples 2,24.

## Arguments

*r* (PLINT *, input)
: Pointer to array with set of unsigned 8-bit integers (0-255) representing the degree of red in the color.

*g* (PLINT *, input)
: Pointer to array with set of unsigned 8-bit integers (0-255) representing the degree of green in the color.

*b* (PLINT *, input)
: Pointer to array with set of unsigned 8-bit integers (0-255) representing the degree of blue in the color.

*ncol0* (PLINT, input)
: Number of items in the *r* , *g* , and *b* arrays.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
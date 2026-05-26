---
title: "plsmema(3): Set memory area to be plotted - Linux man page"
source: "https://linux.die.net/man/3/plsmema"
---

# plsmema(3) - Linux man page

## Name

**plsmema** - Set the memory area to be plotted (RGBA)

## Synopsis

**plsmema** ( *maxx* , *maxy* , *plotmem* )

## Description

Set the memory area to be plotted (with the memcairo driver) as the dev member of the stream structure. Also set the number of pixels in the memory passed in *plotmem* , which is a block of memory *maxy* by *maxx* by 4 bytes long, say: 480 x 640 x 4 (Y, X, RGBA)

This memory will have to be freed by the user!

Redacted form: **plsmema(maxx, maxy, plotmem)**

This function is not used in any examples.

## Arguments

*maxx* (PLINT, input)
: Size of memory area in the X coordinate.

*maxy* (PLINT, input)
: Size of memory area in the Y coordinate.

*plotmem* (void *, input)
: Pointer to the beginning of the user-supplied memory area.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
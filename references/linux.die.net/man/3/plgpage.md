---
title: "plgpage(3): page parameters - Linux man page"
source: "https://linux.die.net/man/3/plgpage"
---

# plgpage(3) - Linux man page

## Name

**plgpage** - Get page parameters

## Synopsis

**plgpage** ( *xp* , *yp* , *xleng* , *yleng* , *xoff* , *yoff* )

## Description

Gets the current page configuration. The length and offset values are expressed in units that are specific to the current driver. For instance: screen drivers will usually interpret them as number of pixels, whereas printer drivers will usually use mm.

Redacted form: **plgpage(xp, yp, xleng, yleng, xoff, yoff)**

This function is used in example 31.

## Arguments

*xp* (PLFLT *, output)
: Pointer to number of pixels/inch (DPI), x.

*yp* (PLFLT *, output)
: Pointer to number of pixels/inch (DPI) in y.

*xleng* (PLINT *, output)
: Pointer to x page length value.

*yleng* (PLINT *, output)
: Pointer to y page length value.

*xoff* (PLINT *, output)
: Pointer to x page offset.

*yoff* (PLINT *, output)
: Pointer to y page offset.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
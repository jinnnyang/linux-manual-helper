---
title: "plspage(3): Set page parameters - Linux man page"
source: "https://linux.die.net/man/3/plspage"
---

# plspage(3) - Linux man page

## Name

**plspage** - Set page parameters

## Synopsis

**plspage** ( *xp* , *yp* , *xleng* , *yleng* , *xoff* , *yoff* )

## Description

Sets the page configuration (optional). If an individual parameter is zero then that parameter value is not updated. Not all parameters are recognized by all drivers and the interpretation is device-dependent. The X-window driver uses the length and offset parameters to determine the window size and location. The length and offset values are expressed in units that are specific to the current driver. For instance: screen drivers will usually interpret them as number of pixels, whereas printer drivers will usually use mm. This routine, if used, must be called before initializing PLplot.

Redacted form: **plspage(xp, yp, xleng, yleng, xoff, yoff)**

This function is used in example 31.

## Arguments

*xp* (PLFLT, input)
: Number of pixels/inch (DPI), x.

*yp* (PLFLT, input)
: Number of pixels/inch (DPI), y.

*xleng* (PLINT , input)
: Page length, x.

*yleng* (PLINT, input)
: Page length, y.

*xoff* (PLINT, input)
: Page offset, x.

*yoff* (PLINT, input)
: Page offset, y.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
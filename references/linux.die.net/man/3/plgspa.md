---
title: "plgspa(3): current subpage parameters - Linux man page"
source: "https://linux.die.net/man/3/plgspa"
---

# plgspa(3) - Linux man page

## Name

**plgspa** - Get current subpage parameters

## Synopsis

**plgspa** ( *xmin* , *xmax* , *ymin* , *ymax* )

## Description

Gets the size of the current subpage in millimeters measured from the bottom left hand corner of the output device page or screen. Can be used in conjunction with ***plsvpa** (3plplot)* for setting the size of a viewport in absolute coordinates (millimeters).

Redacted form: **plgspa(xmin, xmax, ymin, ymax)**

This function is used in example 23.

## Arguments

*xmin* (PLFLT *, output)
: Pointer to variable with position of left hand edge of subpage in millimeters.

*xmax* (PLFLT *, output)
: Pointer to variable with position of right hand edge of subpage in millimeters.

*ymin* (PLFLT *, output)
: Pointer to variable with position of bottom edge of subpage in millimeters.

*ymax* (PLFLT *, output)
: Pointer to variable with position of top edge of subpage in millimeters.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
---
title: plsvpa(3) - Linux man page
source: "https://linux.die.net/man/3/plsvpa"
---

# plsvpa(3) - Linux man page

## Name

**plsvpa** - Specify viewport in absolute coordinates

## Synopsis

**plsvpa** ( *xmin* , *xmax* , *ymin* , *ymax* )

## Description

Alternate routine to ***plvpor** (3plplot)* for setting up the viewport. This routine should be used only if the viewport is required to have a definite size in millimeters. The routine ***plgspa** (3plplot)* is useful for finding out the size of the current subpage.

Redacted form: **plsvpa(xmin, xmax, ymin, ymax)**

This function is used in example 10.

## Arguments

*xmin* (PLFLT, input)
: The distance of the left-hand edge of the viewport from the left-hand edge of the subpage in millimeters.

*xmax* (PLFLT, input)
: The distance of the right-hand edge of the viewport from the left-hand edge of the subpage in millimeters.

*ymin* (PLFLT, input)
: The distance of the bottom edge of the viewport from the bottom edge of the subpage in millimeters.

*ymax* (PLFLT, input)
: The distance of the top edge of the viewport from the bottom edge of the subpage in millimeters.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
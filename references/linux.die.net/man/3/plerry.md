---
title: "plerry(3): Draw y error bar - Linux man page"
source: "https://linux.die.net/man/3/plerry"
---

# plerry(3) - Linux man page

## Name

**plerry** - Draw y error bar

## Synopsis

**plerry** ( *n* , *x* , *ymin* , *ymax* )

## Description

Draws a set of *n* vertical error bars, the i'th error bar extending from *ymin* [i] to *ymax* [i] at x coordinate *x* [i]. The terminals of the error bar are of length equal to the minor tick length (settable using ***plsmin** (3plplot)* ).

Redacted form: General: **plerry(x, ymin, ymax)** Perl/PDL: **plerry(n, x, ymin, ymax)**

This function is used in example 29.

## Arguments

*n* (PLINT, input)
: Number of error bars to draw.

*x* (PLFLT *, input)
: Pointer to array with x coordinates of error bars.

*ymin* (PLFLT *, input)
: Pointer to array with y coordinates of lower endpoint of error bars.

*ymax* (PLFLT *, input)
: Pointer to array with y coordinate of upper endpoint of error bar.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
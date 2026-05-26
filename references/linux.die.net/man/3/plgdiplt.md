---
title: plgdiplt(3) - Linux man page
source: "https://linux.die.net/man/3/plgdiplt"
---

# plgdiplt(3) - Linux man page

## Name

**plgdiplt** - Get parameters that define current plot-space window

## Synopsis

**plgdiplt** ( *p_xmin* , *p_ymin* , *p_xmax* , *p_ymax* )

## Description

Get relative minima and maxima that define current plot-space window. If ***plsdiplt** (3plplot)* has not been called the default values pointed to by *p_xmin* , *p_ymin* , *p_xmax* , and *p_ymax* will be 0., 0., 1., and 1.

Redacted form: **plgdiplt(p_xmin, p_ymin, p_xmax, p_ymax)**

This function is used in example 31.

## Arguments

*p_xmin* (PLFLT *, output)
: Pointer to relative minimum in x.

*p_ymin* (PLFLT *, output)
: Pointer to relative minimum in y.

*p_xmax* (PLFLT *, output)
: Pointer to relative maximum in x.

*p_ymax* (PLFLT *, output)
: Pointer to relative maximum in y.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
---
title: plsdiplt(3) - Linux man page
source: "https://linux.die.net/man/3/plsdiplt"
---

# plsdiplt(3) - Linux man page

## Name

**plsdiplt** - Set parameters that define current plot-space window

## Synopsis

**plsdiplt** ( *xmin* , *ymin* , *xmax* , *ymax* )

## Description

Set relative minima and maxima that define the current plot-space window. If ***plsdiplt** (3plplot)* is not called the default values of *xmin* , *ymin* , *xmax* , and *ymax* are 0., 0., 1., and 1.

Redacted form: **plsdiplt(xmin, ymin, xmax, ymax)**

This function is used in example 31.

## Arguments

*xmin* (PLFLT, input)
: Relative minimum in x.

*ymin* (PLFLT, input)
: Relative minimum in y.

*xmax* (PLFLT, input)
: Relative maximum in x.

*ymax* (PLFLT, input)
: Relative maximum in y.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
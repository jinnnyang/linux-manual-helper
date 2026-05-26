---
title: "plsvect(3): Set arrow style for vector plots - Linux man page"
source: "https://linux.die.net/man/3/plsvect"
---

# plsvect(3) - Linux man page

## Name

**plsvect** - Set arrow style for vector plots

## Synopsis

**plsvect** ( *arrowx* , *arrowy* , *npts* , *fill* )

## Description

Set the style for the arrow used by ***plvect** (3plplot)* to plot vectors.

Redacted form: **plsvect(arrowx, arrowy, fill)**

This function is used in example 22.

## Arguments

*arrowx, arrowy* (PLFLT *,input)
: Pointers to a pair of arrays containing the x and y points which make up the arrow. The arrow is plotted by joining these points to form a polygon. The scaling assumes that the x and y points in the arrow lie in the range -0.5 <= x,y <= 0.5.

*npts* (PLINT,input)
: Number of points in the arrays *arrowx* and *arrowy* .

*fill* (PLBOOL,input)
: If *fill* is true then the arrow is closed, if *fill* is false then the arrow is open.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
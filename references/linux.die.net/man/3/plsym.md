---
title: "plsym(3): Plots symbol at specified points - Linux man page"
source: "https://linux.die.net/man/3/plsym"
---

# plsym(3) - Linux man page

## Name

**plsym** - Plots a symbol at the specified points

## Synopsis

**plsym** ( *n* , *x* , *y* , *code* )

## Description

Marks out a set of *n* points at positions ( *x* [i], *y* [i]), using the symbol defined by *code* . The code is interpreted as an index in the Hershey font tables.

Redacted form: **plsym(x, y, code)**

This function is used in example 7.

## Arguments

*n* (PLINT, input)
: Number of points to be marked.

*x* (PLFLT *, input)
: Pointer to array with set of x coordinate values for the points.

*y* (PLFLT *, input)
: Pointer to array with set of y coordinate values for the points.

*code* (PLINT, input)
: Code number for the symbol to be plotted.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
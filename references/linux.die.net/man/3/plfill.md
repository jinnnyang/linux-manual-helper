---
title: "plfill(3): Draw filled polygon - Linux man page"
source: "https://linux.die.net/man/3/plfill"
---

# plfill(3) - Linux man page

## Name

**plfill** - Draw filled polygon

## Synopsis

**plfill** ( *n* , *x* , *y* )

## Description

Fills the polygon defined by the *n* points ( *x* [i], *y* [i]) using the pattern defined by ***plpsty** (3plplot)* or ***plpat** (3plplot)* . The routine will automatically close the polygon between the last and first vertices. If multiple closed polygons are passed in *x* and *y* then ***plfill** (3plplot)* will fill in between them.

Redacted form: **plfill(x,y)**

This function is used in examples 12,13,15,16,21,24,25.

## Arguments

*n* (PLINT, input)
: Number of vertices in polygon.

*x* (PLFLT *, input)
: Pointer to array with x coordinates of vertices.

*y* (PLFLT *, input)
: Pointer to array with y coordinates of vertices.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
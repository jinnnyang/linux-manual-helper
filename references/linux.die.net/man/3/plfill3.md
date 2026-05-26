---
title: "plfill3(3): Draw filled polygon in 3D - Linux man page"
source: "https://linux.die.net/man/3/plfill3"
---

# plfill3(3) - Linux man page

## Name

**plfill3** - Draw filled polygon in 3D

## Synopsis

**plfill3** ( *n* , *x* , *y* , *z* )

## Description

Fills the 3D polygon defined by the *n* points in the *x* , *y* , and *z* arrays using the pattern defined by ***plpsty** (3plplot)* or ***plpat** (3plplot)* . The routine will automatically close the polygon between the last and first vertices. If multiple closed polygons are passed in *x* , *y* , and *z* then ***plfill3** (3plplot)* will fill in between them.

Redacted form: General: **plfill3(x, y, z)** Perl/PDL: **plfill3(n, x, y, z)**

This function is used in example 15.

## Arguments

*n* (PLINT, input)
: Number of vertices in polygon.

*x* (PLFLT *, input)
: Pointer to array with x coordinates of vertices.

*y* (PLFLT *, input)
: Pointer to array with y coordinates of vertices.

*z* (PLFLT *, input)
: Pointer to array with z coordinates of vertices.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
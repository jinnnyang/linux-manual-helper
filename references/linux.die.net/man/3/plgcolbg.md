---
title: plgcolbg(3) - Linux man page
source: "https://linux.die.net/man/3/plgcolbg"
---

# plgcolbg(3) - Linux man page

## Name

**plgcolbg** - Returns the background color (cmap0[0]) by 8-bit RGB value

## Synopsis

**plgcolbg** ( *r* , *g* , *b* )

## Description

Returns the background color (cmap0[0]) by 8-bit RGB value.

Redacted form: **plgcolbg(r, g, b)**

This function is used in example 31.

## Arguments

*r* (PLINT *, output)
: Pointer to an unsigned 8-bit integer (0-255) representing the degree of red in the color.

*g* (PLINT *, output)
: Pointer to an unsigned 8-bit integer (0-255) representing the degree of green in the color.

*b* (PLINT *, output)
: Pointer to an unsigned 8-bit integer (0-255) representing the degree of blue in the color.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
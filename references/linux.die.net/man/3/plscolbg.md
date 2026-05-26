---
title: plscolbg(3) - Linux man page
source: "https://linux.die.net/man/3/plscolbg"
---

# plscolbg(3) - Linux man page

## Name

**plscolbg** - Set the background color by 8-bit RGB value

## Synopsis

**plscolbg** ( *r* , *g* , *b* )

## Description

Set the background color (color 0 in color map 0) by 8-bit RGB value (see the PLplot documentation).

Redacted form: **plscolbg(r, g, b)**

This function is used in examples 15,31.

## Arguments

*r* (PLINT, input)
: Unsigned 8-bit integer (0-255) representing the degree of red in the color.

*g* (PLINT, input)
: Unsigned 8-bit integer (0-255) representing the degree of green in the color.

*b* (PLINT, input)
: Unsigned 8-bit integer (0-255) representing the degree of blue in the color.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
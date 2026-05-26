---
title: plgdidev(3) - Linux man page
source: "https://linux.die.net/man/3/plgdidev"
---

# plgdidev(3) - Linux man page

## Name

**plgdidev** - Get parameters that define current device-space window

## Synopsis

**plgdidev** ( *p_mar* , *p_aspect* , *p_jx* , *p_jy* )

## Description

Get relative margin width, aspect ratio, and relative justification that define current device-space window. If ***plsdidev** (3plplot)* has not been called the default values pointed to by *p_mar* , *p_aspect* , *p_jx* , and *p_jy* will all be 0.

Redacted form: **plgdidev(p_mar, p_aspect, p_jx, p_jy)**

This function is used in example 31.

## Arguments

*p_mar* (PLFLT *, output)
: Pointer to relative margin width.

*p_aspect* (PLFLT *, output)
: Pointer to aspect ratio.

*p_jx* (PLFLT *, output)
: Pointer to relative justification in x.

*p_jy* (PLFLT *, output)
: Pointer to relative justification in y.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
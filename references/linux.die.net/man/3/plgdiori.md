---
title: "plgdiori(3): plot orientation - Linux man page"
source: "https://linux.die.net/man/3/plgdiori"
---

# plgdiori(3) - Linux man page

## Name

**plgdiori** - Get plot orientation

## Synopsis

**plgdiori** ( *p_rot* )

## Description

Get plot orientation parameter which is multiplied by 90 degrees to obtain the angle of rotation. Note, arbitrary rotation parameters such as 0.2 (corresponding to 18 degrees) are possible, but the usual values for the rotation parameter are 0., 1., 2., and 3. corresponding to 0 degrees (landscape mode), 90 degrees (portrait mode), 180 degrees (seascape mode), and 270 degrees (upside-down mode). If ***plsdiori** (3plplot)* has not been called the default value pointed to by *p_rot* will be 0.

Redacted form: **plgdiori(p_rot)**

This function is not used in any examples.

## Arguments

*p_rot* (PLFLT *, output)
: Pointer to orientation parameter.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
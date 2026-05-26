---
title: plgvpd(3) - Linux man page
source: "https://linux.die.net/man/3/plgvpd"
---

# plgvpd(3) - Linux man page

## Name

**plgvpd** - Get viewport limits in normalized device coordinates

## Synopsis

**plgvpd** ( *p_xmin* , *p_xmax* , *p_ymin* , *p_ymax* )

## Description

Get viewport limits in normalized device coordinates.

Redacted form: General: **plgvpd(p_xmin, p_xmax, p_ymin, p_ymax)** Perl/PDL: Not available?

This function is used in example 31.

## Arguments

*p_xmin* (PLFLT *, output)
: Lower viewport limit of the normalized device coordinate in x.

*p_xmax* (PLFLT *, output)
: Upper viewport limit of the normalized device coordinate in x.

*p_ymin* (PLFLT *, output)
: Lower viewport limit of the normalized device coordinate in y.

*p_ymax* (PLFLT *, output)
: Upper viewport limit of the normalized device coordinate in y.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
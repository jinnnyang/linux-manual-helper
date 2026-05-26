---
title: plscmap1n(3) - Linux man page
source: "https://linux.die.net/man/3/plscmap1n"
---

# plscmap1n(3) - Linux man page

## Name

**plscmap1n** - Set number of colors in color map1

## Synopsis

***plscmap1n** (* ncol1)

## Description

Set number of colors in color map1, (re-)allocate color map1, and set default values if this is the first allocation (see the PLplot documentation).

Redacted form: ***plscmap1n(ncol1)***

This function is used in examples 8,11,20,21.

## Arguments

*ncol1* (PLINT, input)
: Number of colors that will be allocated in the map1 palette. If this number is zero or less, then the value from the previous call to ***plscmap1n** (3plplot)* is used and if there is no previous call, then a default value is used.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
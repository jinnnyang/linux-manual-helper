---
title: "plgyax(3): y axis parameters - Linux man page"
source: "https://linux.die.net/man/3/plgyax"
---

# plgyax(3) - Linux man page

## Name

**plgyax** - Get y axis parameters

## Synopsis

**plgyax** ( *digmax* , *digits* )

## Description

Identical to ***plgxax** (3plplot)* , except that arguments are flags for y axis. See the description of ***plgxax** (3plplot)* for more detail.

Redacted form: **plgyax(digmax, digits)**

This function is used in example 31.

## Arguments

*digmax* (PLINT *, output)
: Pointer to variable with the maximum number of digits for the y axis. If nonzero, the printed label has been switched to a floating point representation when the number of digits exceeds *digmax* .

*digits* (PLINT *, output)
: Pointer to variable with the actual number of digits for the numeric labels (y axis) from the last plot.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
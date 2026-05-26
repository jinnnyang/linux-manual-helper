---
title: "plgzax(3): z axis parameters - Linux man page"
source: "https://linux.die.net/man/3/plgzax"
---

# plgzax(3) - Linux man page

## Name

**plgzax** - Get z axis parameters

## Synopsis

**plgzax** ( *digmax* , *digits* )

## Description

Identical to ***plgxax** (3plplot)* , except that arguments are flags for z axis. See the description of ***plgxax** (3plplot)* for more detail.

Redacted form: **plgzax(digmax, digits)**

This function is used in example 31.

## Arguments

*digmax* (PLINT *, output)
: Pointer to variable with the maximum number of digits for the z axis. If nonzero, the printed label has been switched to a floating point representation when the number of digits exceeds *digmax* .

*digits* (PLINT *, output)
: Pointer to variable with the actual number of digits for the numeric labels (z axis) from the last plot.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
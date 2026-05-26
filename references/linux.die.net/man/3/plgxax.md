---
title: "plgxax(3): x axis parameters - Linux man page"
source: "https://linux.die.net/man/3/plgxax"
---

# plgxax(3) - Linux man page

## Name

**plgxax** - Get x axis parameters

## Synopsis

**plgxax** ( *digmax* , *digits* )

## Description

Returns current values of the *digmax* and *digits* flags for the x axis. *digits* is updated after the plot is drawn, so this routine should only be called after the call to ***plbox** (3plplot)* (or ***plbox3** (3plplot)* ) is complete. See the PLplot documentation for more information.

Redacted form: **plgxax(digmax, digits)**

This function is used in example 31.

## Arguments

*digmax* (PLINT *, output)
: Pointer to variable with the maximum number of digits for the x axis. If nonzero, the printed label has been switched to a floating point representation when the number of digits exceeds *digmax* .

*digits* (PLINT *, output)
: Pointer to variable with the actual number of digits for the numeric labels (x axis) from the last plot.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
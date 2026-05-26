---
title: "plsxax(3): Set x axis parameters - Linux man page"
source: "https://linux.die.net/man/3/plsxax"
---

# plsxax(3) - Linux man page

## Name

**plsxax** - Set x axis parameters

## Synopsis

**plsxax** ( *digmax* , *digits* )

## Description

Sets values of the *digmax* and *digits* flags for the x axis. See the PLplot documentation for more information.

Redacted form: **plsxax(digmax, digits)**

This function is used in example 31.

## Arguments

*digmax* (PLINT, input)
: Variable to set the maximum number of digits for the x axis. If nonzero, the printed label will be switched to a floating point representation when the number of digits exceeds *digmax* .

*digits* (PLINT, input)
: Field digits value. Currently, changing its value here has no effect since it is set only by ***plbox** (3plplot)* or ***plbox3** (3plplot)* . However, the user may obtain its value after a call to either of these functions by calling ***plgxax** (3plplot)* .

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
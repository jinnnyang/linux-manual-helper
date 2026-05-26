---
title: pl_setcontlabelformat(3) - Linux man page
source: "https://linux.die.net/man/3/pl_setcontlabelformat"
---

# pl_setcontlabelformat(3) - Linux man page

## Name

**pl_setcontlabelformat** - Set format of numerical label for contours

## Synopsis

**pl_setcontlabelformat** ( *lexp* , *sigdig* )

## Description

Set format of numerical label for contours.

Redacted form: **pl_setcontlabelformat(lexp, sigdig)**

This function is used example 9.

## Arguments

*lexp* (PLINT, input)
: If the contour numerical label is greater than 10^(lexp) or less than 10^(-lexp), then the exponential format is used. Default value of lexp is 4.

*sigdig* (PLINT, input)
: Number of significant digits. Default value is 2.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
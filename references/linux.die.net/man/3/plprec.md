---
title: "plprec(3): Set precision in numeric labels - Linux man page"
source: "https://linux.die.net/man/3/plprec"
---

# plprec(3) - Linux man page

## Name

**plprec** - Set precision in numeric labels

## Synopsis

**plprec** ( *set* , *prec* )

## Description

Sets the number of places after the decimal point in numeric labels.

Redacted form: **plprec(set, prec)**

This function is used in example 29.

## Arguments

*set* (PLINT, input)
: If *set* is equal to 0 then PLplot automatically determines the number of places to use after the decimal point in numeric labels (like those used to label axes). If *set* is 1 then *prec* sets the number of places.

*prec* (PLINT, input)
: The number of characters to draw after the decimal point in numeric labels.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
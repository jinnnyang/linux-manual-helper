---
title: "plschr(3): Set char size - Linux man page"
source: "https://linux.die.net/man/3/plschr"
---

# plschr(3) - Linux man page

## Name

**plschr** - Set character size

## Synopsis

**plschr** ( *def* , *scale* )

## Description

This sets up the size of all subsequent characters drawn. The actual height of a character is the product of the default character size and a scaling factor.

Redacted form: **plschr(def, scale)**

This function is used in example 2,13,23,24.

## Arguments

*def* (PLFLT, input)
: The default height of a character in millimeters, should be set to zero if the default height is to remain unchanged.

*scale* (PLFLT, input)
: Scale factor to be applied to default to get actual character height.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
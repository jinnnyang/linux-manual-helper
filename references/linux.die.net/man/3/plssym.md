---
title: "plssym(3): Set symbol size - Linux man page"
source: "https://linux.die.net/man/3/plssym"
---

# plssym(3) - Linux man page

## Name

**plssym** - Set symbol size

## Synopsis

**plssym** ( *def* , *scale* )

## Description

This sets up the size of all subsequent symbols drawn by ***plpoin** (3plplot)* and ***plsym** (3plplot)* . The actual height of a symbol is the product of the default symbol size and a scaling factor as for the character height.

Redacted form: **plssym(def, scale)**

This function is used in example 29.

## Arguments

*def* (PLFLT, input)
: The default height of a symbol in millimeters, should be set to zero if the default height is to remain unchanged.

*scale* (PLFLT, input)
: Scale factor to be applied to default to get actual symbol height.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
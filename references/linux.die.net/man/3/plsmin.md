---
title: "plsmin(3): Set length of minor ticks - Linux man page"
source: "https://linux.die.net/man/3/plsmin"
---

# plsmin(3) - Linux man page

## Name

**plsmin** - Set length of minor ticks

## Synopsis

**plsmin** ( *def* , *scale* )

## Description

This sets up the length of the minor ticks and the length of the terminals on error bars. The actual length is the product of the default length and a scaling factor as for character height.

Redacted form: **plsmin(def, scale)**

This function is used in example 29.

## Arguments

*def* (PLFLT, input)
: The default length of a minor tick in millimeters, should be set to zero if the default length is to remain unchanged.

*scale* (PLFLT, input)
: Scale factor to be applied to default to get actual tick length.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
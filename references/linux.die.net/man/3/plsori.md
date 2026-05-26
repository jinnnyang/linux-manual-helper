---
title: "plsori(3): Set orientation - Linux man page"
source: "https://linux.die.net/man/3/plsori"
---

# plsori(3) - Linux man page

## Name

**plsori** - Set orientation

## Synopsis

***plsori** (* ori)

## Description

Set integer plot orientation parameter. This function is identical to ***plsdiori** (3plplot)* except for the type of the argument, and should be used in the same way. See the PLplot documentation for details.

Redacted form: ***plsori(ori)***

This function is used in example 3.

## Arguments

*ori* (PLINT, input)
: Orientation value (0 for landscape, 1 for portrait, etc.) The value is multiplied by 90 degrees to get the angle.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
---
title: "pllsty(3): Select line style - Linux man page"
source: "https://linux.die.net/man/3/pllsty"
---

# pllsty(3) - Linux man page

## Name

**pllsty** - Select line style

## Synopsis

***pllsty** (* n)

## Description

This sets the line style according to one of eight predefined patterns (also see ***plstyl** (3plplot)* ).

Redacted form: *****pllsty** (n)***

This function is used in examples 9,12,22,25.

## Arguments

*n* (PLINT, input)
: Integer value between 1 and 8. Line style 1 is a continuous line, line style 2 is a line with short dashes and gaps, line style 3 is a line with long dashes and gaps, line style 4 has long dashes and short gaps and so on.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
---
title: "plpat(3): Set area fill pattern - Linux man page"
source: "https://linux.die.net/man/3/plpat"
---

# plpat(3) - Linux man page

## Name

**plpat** - Set area fill pattern

## Synopsis

**plpat** ( *nlin* , *inc* , *del* )

## Description

Sets the area fill pattern. The pattern consists of 1 or 2 sets of parallel lines with specified inclinations and spacings. The arguments to this routine are the number of sets to use (1 or 2) followed by two pointers to integer arrays (of 1 or 2 elements) specifying the inclinations in tenths of a degree and the spacing in micrometers. (also see ***plpsty** (3plplot)* )

Redacted form: General: **plpat(inc, del)** Perl/PDL: **plpat(nlin, inc, del)**

This function is used in example 15.

## Arguments

*nlin* (PLINT, input)
: Number of sets of lines making up the pattern, either 1 or 2.

*inc* (PLINT *, input)
: Pointer to array with *nlin* elements. Specifies the line inclination in tenths of a degree. (Should be between -900 and 900).

*del* (PLINT *, input)
: Pointer to array with *nlin* elements. Specifies the spacing in micrometers between the lines making up the pattern.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
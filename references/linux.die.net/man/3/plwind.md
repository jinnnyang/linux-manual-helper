---
title: plwind(3) - Linux man page
source: "https://linux.die.net/man/3/plwind"
---

# plwind(3) - Linux man page

## Name

**plwind** - Specify world coordinates of viewport boundaries

## Synopsis

**plwind** ( *xmin* , *xmax* , *ymin* , *ymax* )

## Description

Sets up the world coordinates of the edges of the viewport.

Redacted form: **plwind(xmin, xmax, ymin, ymax)**

This function is used in examples 1,2,4,6-12,14-16,18,21,23-27,29,31.

## Arguments

*xmin* (PLFLT, input)
: The world x coordinate of the left-hand edge of the viewport.

*xmax* (PLFLT, input)
: The world x coordinate of the right-hand edge of the viewport.

*ymin* (PLFLT, input)
: The world y coordinate of the bottom edge of the viewport.

*ymax* (PLFLT, input)
: The world y coordinate of the top edge of the viewport.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
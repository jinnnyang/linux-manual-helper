---
title: "plcol0(3): Set color, map0 - Linux man page"
source: "https://linux.die.net/man/3/plcol0"
---

# plcol0(3) - Linux man page

## Name

**plcol0** - Set color, map0

## Synopsis

**plcol0** ( *color* )

## Description

Sets the color for color map0 (see the PLplot documentation).

Redacted form: **plcol0(color)**

This function is used in examples 1-9,11-16,18-27,29.

## Arguments

*color* (PLINT, input)

: Integer representing the color. The defaults at present are (these may change):
: 
  0 black (default background)  
  1 red (default foreground)  
  2 yellow  
  3 green  
  4 aquamarine  
  5 pink  
  6 wheat  
  7 grey  
  8 brown  
  9 blue  
  10 BlueViolet  
  11 cyan  
  12 turquoise  
  13 magenta  
  14 salmon  
  15 white
  
  Use **plscmap0** (3plplot) to change the entire map0 color palette and **plscol0** (3plplot) to change an individual color in the map0 color palette.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
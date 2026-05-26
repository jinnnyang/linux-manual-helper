---
title: plsdimap(3) - Linux man page
source: "https://linux.die.net/man/3/plsdimap"
---

# plsdimap(3) - Linux man page

## Name

**plsdimap** - Set up transformation from metafile coordinates

## Synopsis

**plsdimap** ( *dimxmin* , *dimxmax* , *dimymin* , *dimymax* , *dimxpmm* , *dimypmm* )

## Description

Set up transformation from metafile coordinates. The size of the plot is scaled so as to preserve aspect ratio. This isn't intended to be a general-purpose facility just yet (not sure why the user would need it, for one).

Redacted form: **plsdimap(dimxmin, dimxmax, dimymin, dimymax, dimxpmm, dimypmm)**

This function is not used in any examples.

## Arguments

*dimxmin* (PLINT, input)
: NEEDS DOCUMENTATION

*dimxmax* (PLINT, input)
: NEEDS DOCUMENTATION

*dimymin* (PLINT, input)
: NEEDS DOCUMENTATION

*dimymax* (PLINT, input)
: NEEDS DOCUMENTATION

*dimxpmm* (PLFLT, input)
: NEEDS DOCUMENTATION

*dimypmm* (PLFLT, input)
: NEEDS DOCUMENTATION

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
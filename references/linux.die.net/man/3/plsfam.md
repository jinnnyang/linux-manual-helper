---
title: "plsfam(3): Set family file parameters - Linux man page"
source: "https://linux.die.net/man/3/plsfam"
---

# plsfam(3) - Linux man page

## Name

**plsfam** - Set family file parameters

## Synopsis

**plsfam** ( *fam* , *num* , *bmax* )

## Description

Sets variables dealing with output file familying. Does nothing if familying not supported by the driver. This routine, if used, must be called before initializing PLplot. See the PLplot documentation for more information.

Redacted form: **plsfam(fam, num, bmax)**

This function is used in examples 14,31.

## Arguments

*fam* (PLINT, input)
: Family flag (Boolean). If nonzero, familying is enabled.

*num* (PLINT, input)
: Current family file number.

*bmax* (PLINT, input)
: Maximum file size (in bytes) for a family file.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
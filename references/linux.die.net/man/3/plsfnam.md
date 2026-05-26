---
title: "plsfnam(3): Set output file name - Linux man page"
source: "https://linux.die.net/man/3/plsfnam"
---

# plsfnam(3) - Linux man page

## Name

**plsfnam** - Set output file name

## Synopsis

**plsfnam** ( *fnam* )

## Description

Sets the current output file name, if applicable. If the file name has not been specified and is required by the driver, the user will be prompted for it. If using the X-windows output driver, this sets the display name. This routine, if used, must be called before initializing PLplot.

Redacted form: **plsfnam(fnam)**

This function is used in examples 1,20.

## Arguments

*fnam* (const char *, input)
: Pointer to file name string.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
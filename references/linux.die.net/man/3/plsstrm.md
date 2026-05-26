---
title: "plsstrm(3): Set current output stream - Linux man page"
source: "https://linux.die.net/man/3/plsstrm"
---

# plsstrm(3) - Linux man page

## Name

**plsstrm** - Set current output stream

## Synopsis

**plsstrm** ( *strm* )

## Description

Sets the number of the current output stream. The stream number defaults to 0 unless changed by this routine. The first use of this routine must be followed by a call initializing PLplot (e.g. ***plstar** (3plplot)* ).

Redacted form: **plsstrm(strm)**

This function is examples 1,14,20.

## Arguments

*strm* (PLINT, input)
: The current stream number.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
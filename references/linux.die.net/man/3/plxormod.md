---
title: "plxormod(3): Enter/leave xor mode - Linux man page"
source: "https://linux.die.net/man/3/plxormod"
---

# plxormod(3) - Linux man page

## Name

**plxormod** - Enter or leave xor mode

## Synopsis

**plxormod** ( *mode* , *status* )

## Description

Enter (when *mode* is true) or leave (when *mode* is false) xor mode for those drivers (e.g., the xwin driver) that support it. Enables erasing plots by drawing twice the same line, symbol, etc. If driver is not capable of xor operation it returns a *status* of false.

Redacted form: **plxormod(mode, status)**

This function is used in examples 1,20.

## Arguments

*mode* (PLBOOL, input)
: *mode* is true means enter xor mode and *mode* is false means leave xor mode.

*status* (PLBOOL *, output)
: Pointer to status. Returned *mode* status of true (false) means driver is capable (incapable) of xor mode.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
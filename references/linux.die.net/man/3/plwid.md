---
title: "plwid(3): Set pen width - Linux man page"
source: "https://linux.die.net/man/3/plwid"
---

# plwid(3) - Linux man page

## Name

**plwid** - Set pen width

## Synopsis

**plwid** ( *width* )

## Description

Sets the pen width.

Redacted form: **plwid(width)**

This function is used in examples 1,2.

## Arguments

*width* (PLINT, input)
: The desired pen width. If *width* is negative or the same as the previous value no action is taken. *width* = 0 should be interpreted as as the minimum valid pen width for the device. The interpretation of positive *width* values is also device dependent.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
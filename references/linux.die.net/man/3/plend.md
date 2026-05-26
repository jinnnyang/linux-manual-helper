---
title: "plend(3): End plotting session - Linux man page"
source: "https://linux.die.net/man/3/plend"
---

# plend(3) - Linux man page

## Name

**plend** - End plotting session

## Synopsis

**plend** ()

## Description

Ends a plotting session, tidies up all the output files, switches interactive devices back into text mode and frees up any memory that was allocated. Must be called before end of program.

By default, PLplot's interactive devices (Xwin, TK, etc.) go into a wait state after a call to plend or other functions which trigger the end of a plot page. To avoid this, use the ***plspause** (3plplot)* function.

Redacted form: **plend()**

This function is used in all of the examples.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
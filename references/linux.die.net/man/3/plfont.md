---
title: "plfont(3): Set char font - Linux man page"
source: "https://linux.die.net/man/3/plfont"
---

# plfont(3) - Linux man page

## Name

**plfont** - Set character font

## Synopsis

**plfont** ( *font* )

## Description

Sets the default character font for subsequent character drawing. Also affects symbols produced by ***plpoin** (3plplot)* . This routine has no effect unless the extended character set is loaded (see ***plfontld** (3plplot)* ).

Redacted form: **plfont(font)**

This function is used in examples 1,2,4,7,13,24,26.

## Arguments

*font* (PLINT, input)
: Specifies the font: 1: Normal font (simplest and fastest) 2: Roman font 3: Italic font 4: Script font

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
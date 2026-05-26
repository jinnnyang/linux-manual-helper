---
title: "plfontld(3): Load char font - Linux man page"
source: "https://linux.die.net/man/3/plfontld"
---

# plfontld(3) - Linux man page

## Name

**plfontld** - Load character font

## Synopsis

**plfontld** ( *set* )

## Description

Sets the character set to use for subsequent character drawing. May be called before initializing PLplot.

Redacted form: **plfontld(set)**

This function is used in examples 1,7.

## Arguments

*set* (PLINT, input)
: Specifies the character set to load: 0: Standard character set 1: Extended character set

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
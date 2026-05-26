---
title: "plsetopt(3): Set any option - Linux man page"
source: "https://linux.die.net/man/3/plsetopt"
---

# plsetopt(3) - Linux man page

## Name

**plsetopt** - Set any command-line option

## Synopsis

int **plsetopt** ( *opt* , *optarg* )

## Description

Set any command-line option internally from a program before it invokes ***plinit** (3plplot)* . opt is the name of the command-line option and optarg is the corresponding command-line option argument.

This function returns 0 on success.

Redacted form: **plsetopt(opt, optarg)**

This function is used in example 14.

## Arguments

*opt* (const char *, input)
: Pointer to string containing the command-line option.

*optarg* (const char *, input)
: Pointer to string containing the argument of the command-line option.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
---
title: "plsesc(3): Set escape char for text strings - Linux man page"
source: "https://linux.die.net/man/3/plsesc"
---

# plsesc(3) - Linux man page

## Name

**plsesc** - Set the escape character for text strings

## Synopsis

**plsesc** ( *esc* )

## Description

Set the escape character for text strings. From C (in contrast to Fortran 77, see ***plsescfortran77** (3plplot)* ) you pass *esc* as a character. Only selected characters are allowed to prevent the user from shooting himself in the foot (For example, a isn't allowed since it conflicts with C's use of backslash as a character escape). Here are the allowed escape characters and their corresponding decimal ASCII values: !, ASCII 33 #, ASCII 35 $, ASCII 36 %, ASCII 37 &, ASCII 38 *, ASCII 42 @, ASCII 64 ^, ASCII 94 ~, ASCII 126

Redacted form: General: **plsesc(esc)** Perl/PDL: Not available?

This function is used in example 29.

## Arguments

*esc* (char, input)
: Escape character.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).
---
title: dat2gmt(1) - Linux man page
source: "https://linux.die.net/man/1/dat2gmt"
---

# dat2gmt(1) - Linux man page

## Name

dat2gmt - Convert an ASCII file to a binary gmt file

## Synopsis

**dat2gmt** *gmtfile*

## Description

**dat2gmt** reads an ASCII version of a gmt file (made by **gmt2dat** ) from standard input and creates a binary gmt file.

## Examples

To create a gmt file from the ASCII file c2104_fixed.ascii, run

**dat2gmt** c2104_fixed.ascii c2104.gmt

## See Also

***[gmt2dat](https://linux.die.net/man/1/gmt2dat)** (1)* , ***[gmt](https://linux.die.net/man/1/gmt)** (1)*

## References

Wessel, P., and W. H. F. Smith, 2013, The Generic Mapping Tools (GMT) version 4.5.9 Technical Reference & Cookbook, SOEST/NOAA.  
Wessel, P., and W. H. F. Smith, 1998, New, Improved Version of Generic Mapping Tools Released, EOS Trans., AGU, 79 (47), p. 579.  
Wessel, P., and W. H. F. Smith, 1995, New Version of the Generic Mapping Tools Released, EOS Trans., AGU, 76 (33), p. 329.  
Wessel, P., and W. H. F. Smith, 1995, New Version of the Generic Mapping Tools Released, [http://www.agu.org/eos_elec/95154e.html](http://www.agu.org/eos_elec/95154e.html), Copyright 1995 by the American Geophysical Union.  
Wessel, P., and W. H. F. Smith, 1991, Free Software Helps Map and Display Data, EOS Trans., AGU, 72 (41), p. 441.

## Referenced By

**[gmt2bin](https://linux.die.net/man/1/gmt2bin)** (1), **[mgd77togmt](https://linux.die.net/man/1/mgd77togmt)** (1)
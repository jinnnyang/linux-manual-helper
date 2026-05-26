---
title: gmt2dat(1) - Linux man page
source: "https://linux.die.net/man/1/gmt2dat"
---

# gmt2dat(1) - Linux man page

## Name

gmt2dat - Convert a binary gmt file to an ASCII file

## Synopsis

**gmt2dat** *gmtfile*

## Description

**gmt2dat** reads a <legid>.gmt file and converts it to a regular ASCII text file that can be edited using the text editor. The ASCII text is sent to standard output and can be redirected to a file/program/printer, etc.

## Examples

To convert c2104.gmt to ASCII:

**gmt2dat** c2104.gmt > c2104.ascii

## See Also

***[dat2gmt](https://linux.die.net/man/1/dat2gmt)** (1)* , ***[gmt](https://linux.die.net/man/1/gmt)** (1)*

## References

Wessel, P., and W. H. F. Smith, 2013, The Generic Mapping Tools (GMT) version 4.5.9 Technical Reference & Cookbook, SOEST/NOAA.  
Wessel, P., and W. H. F. Smith, 1998, New, Improved Version of Generic Mapping Tools Released, EOS Trans., AGU, 79 (47), p. 579.  
Wessel, P., and W. H. F. Smith, 1995, New Version of the Generic Mapping Tools Released, EOS Trans., AGU, 76 (33), p. 329.  
Wessel, P., and W. H. F. Smith, 1995, New Version of the Generic Mapping Tools Released, [http://www.agu.org/eos_elec/95154e.html](http://www.agu.org/eos_elec/95154e.html), Copyright 1995 by the American Geophysical Union.  
Wessel, P., and W. H. F. Smith, 1991, Free Software Helps Map and Display Data, EOS Trans., AGU, 72 (41), p. 441.
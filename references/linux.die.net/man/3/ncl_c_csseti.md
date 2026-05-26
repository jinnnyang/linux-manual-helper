---
title: "ncl_c_csseti(3): set int valued parameters - Linux man page"
source: "https://linux.die.net/man/3/ncl_c_csseti"
---

# ncl_c_csseti(3) - Linux man page

## Name

c_csseti - set int valued parameters

## Function Prototype

void c_csseti(char *, int);

## Synopsis

void c_csseti (pnam, ival);

## Description

pnam
: A string that specifies the name of the parameter to be set.

ival
: An int value to be assigned to the internal parameter specified by pnam.

## Usage

This routine allows you to set the current value of Cssgrid parameters. For a complete list of parameters available in this utility, see the csgrid_params man page.

## Access

To use c_csseti, load the NCAR Graphics library ngmath.

## See Also

c_csgrid, c_csgeti, csgrid_params.

Complete documentation for Cssgrid is available at URL  
[http://ngwww.ucar.edu/ngdoc/ng/ngmath/csgrid/cshome.html](http://ngwww.ucar.edu/ngdoc/ng/ngmath/csgrid/cshome.html)

## Copyright

Copyright © 2000  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.
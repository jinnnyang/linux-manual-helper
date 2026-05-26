---
title: "ncl_c_ftgeti(3): int valued parameter - Linux man page"
source: "https://linux.die.net/man/3/ncl_c_ftgeti"
---

# ncl_c_ftgeti(3) - Linux man page

## Name

c_ftgeti - retrieve an int valued parameter

## Function Prototype

void c_ftgeti(char *, int *);

## Synopsis

void c_ftgeti (pnam, ival);

## Description

pnam
: The name of the control parameter whose value is to be retrieved.

ival
: *ival will be the value currently assigned to the control parameter whose nam.

## Usage

c_ftgeti is a called to obtain current values for any of the int valued control parameters.

## Access

To use c_ftgeti, load the NCAR Graphics library ngmath.

## See Also

fitgrid_params, c_ftseti

Complete documentation for Fitgrid is available at URL  
[http://ngwww.ucar.edu/ngdoc/ng/ngmath/fitgrid/fithome.html](http://ngwww.ucar.edu/ngdoc/ng/ngmath/fitgrid/fithome.html)

## Copyright

Copyright © 2000  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.
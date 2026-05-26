---
title: "ncl_c_ftgetc(3): string valued parameter - Linux man page"
source: "https://linux.die.net/man/3/ncl_c_ftgetc"
---

# ncl_c_ftgetc(3) - Linux man page

## Name

c_ftgetc - retrieve a string valued parameter

## Function Prototype

void c_ftgetc(char *, char *);

## Synopsis

void c_ftgetc (pnam, cval);

## Description

pnam
: The name of the control parameter whose value is to be retrieved.

cval
: cval will point to a string containing the returned value. The user is required to reserve enough space to store the string.

## Usage

c_ftgetc is a called to obtain current values for any of the string valued control parameters.

## Access

To use c_ftgetc, load the NCAR Graphics library ngmath.

## See Also

fitgrid_params, c_ftsetc

Complete documentation for Fitgrid is available at URL  
[http://ngwww.ucar.edu/ngdoc/ng/ngmath/fitgrid/fithome.html](http://ngwww.ucar.edu/ngdoc/ng/ngmath/fitgrid/fithome.html)

## Copyright

Copyright © 2000  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.
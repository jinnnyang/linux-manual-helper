---
title: ncl_c_nngetc(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_c_nngetc"
---

# ncl_c_nngetc(3) - Linux man page

## Name

c_nngetc - Retrieve values for char valued parameters

## Function Prototype

void c_nngetc(char *, char *);

## Synopsis

void c_nngetc (pnam, cval);

## Description

pnam
: A string that specifies the name of the parameter to be set.

cval
: A string specifying the value to be assigned to the internal parameter specified by pnam.

## Usage

This routine allows you to set the current value of Natgrid parameters. For a complete list of parameters available in this utility, see the natgrid_params man page.

## Access

To use c_nngetc, load the NCAR Graphics library ngmath.

## See Also

natgrid, natgrid_params, c_natgrids, c_nnsetc.

Complete documentation for Natgrid is available at URL  
[http://ngwww.ucar.edu/ngdoc/ng/ngmath/natgrid/nnhome.html](http://ngwww.ucar.edu/ngdoc/ng/ngmath/natgrid/nnhome.html)

## Copyright

Copyright © 2000  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.
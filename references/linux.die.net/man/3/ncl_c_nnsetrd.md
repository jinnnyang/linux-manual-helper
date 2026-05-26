---
title: "ncl_c_nnsetrd(3): Set double valued parameters - Linux man page"
source: "https://linux.die.net/man/3/ncl_c_nnsetrd"
---

# ncl_c_nnsetrd(3) - Linux man page

## Name

c_nnsetrd - Set double valued parameters

## Function Prototype

void c_nnsetrd(char *, double);

## Synopsis

void c_nnsetrd(pnam, dval);

## Description

pnam
: A string that specifies the name of the parameter to be set.

dval
: A double value to be assigned to the internal parameter specified by pnam.

## Usage

This routine allows you to set the current value of Natgrid parameters. For a complete list of parameters available in this utility, see the natgrid_params man page.

## Access

To use c_nnsetrd, load the NCAR Graphics library ngmath.

## See Also

natgrid, natgrid_params, c_natgridd, c_nngetrd.

Complete documentation for Natgrid is available at URL  
[http://ngwww.ucar.edu/ngdoc/ng/ngmath/natgrid/nnhome.html](http://ngwww.ucar.edu/ngdoc/ng/ngmath/natgrid/nnhome.html)

## Copyright

Copyright © 2000  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.
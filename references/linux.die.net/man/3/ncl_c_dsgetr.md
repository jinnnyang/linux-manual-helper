---
title: ncl_c_dsgetr(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_c_dsgetr"
---

# ncl_c_dsgetr(3) - Linux man page

## Name

c_dsgetr - Retrieves the value of an internal parameter of type float.

## Function Prototype

void c_dsgetr(char *, float *);

## Synopsis

c_dsgetr (char *pnam, float *fval)

## Description

pnam

A string that specifies the name of the parameter to get. The name must appear as the first three characters of the string.

fval

*fval will be the value currently assigned to the control parameter whose name is pointed to by pnam.

## Usage

This routine allows you to retrieve the current value of Dsgrid parameters. For a complete list of parameters available in this utility, see the dsgrid_params man page.

## Access

To use c_dsgetr, load the NCAR Graphics library ngmath.

## See Also

c_dsgrid, c_dsgrid_params, c_dsgrid2s, c_dsgrid3s, c_dsgrid2d, c_dsgrid3d, c_dspnt2s, c_dspnt2d, c_dspnt3s, c_dspnt3d c_dssetr.

Complete documentation for Dsgrid is available at URL  
[http://ngwww.ucar.edu/ngdoc/ng/ngmath/dsgrid/dshome.html](http://ngwww.ucar.edu/ngdoc/ng/ngmath/dsgrid/dshome.html)

## Copyright

Copyright © 2000  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.
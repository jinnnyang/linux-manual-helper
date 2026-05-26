---
title: ncl_c_dsgetc(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_c_dsgetc"
---

# ncl_c_dsgetc(3) - Linux man page

## Name

c_dsgetc - Retrieve values for char valued parameters

## Function Prototype

void c_dsgetc(char *, char *);

## Synopsis

void c_dsgetc (char *pnam, char *cval);

## Description

pnam
: A string that specifies the name of the parameter to be set.

cval
: A string specifying the value to be assigned to the internal parameter specified by pnam.

## Usage

This routine allows you to set the current value of Dsgrid parameters. For a complete list of parameters available in this utility, see the dsgrid_params man page.

## Access

To use c_dsgetc, load the NCAR Graphics library ngmath.

## See Also

c_dsgrid, c_dsgrid_params, c_dsgrid2s, c_dsgrid3s, c_dsgrid2d, c_dsgrid3d, c_dspnt2s, c_dspnt2d, c_dspnt3s, c_dspnt3d c_dssetc.

Complete documentation for Dsgrid is available at URL  
[http://ngwww.ucar.edu/ngdoc/ng/ngmath/dsgrid/dshome.html](http://ngwww.ucar.edu/ngdoc/ng/ngmath/dsgrid/dshome.html)

## Copyright

Copyright © 2000  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.
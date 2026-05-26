---
title: ncl_dssetc(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_dssetc"
---

# ncl_dssetc(3) - Linux man page

## Name

DSSETC - Sets the value of an internal parameter of type CHARACTER.

## Synopsis

CALL DSSETC (PNAM, CVAL);

## Description

PNAM

A character string that specifies the name of the parameter to be set. The name must appear as the first three characters of the string.

CVAL

A character string that is the value to be assigned to the internal parameter specified by pnam.

## Usage

This function allows you to set the current value of Dsgrid parameters. For a complete list of parameters available in this utility, see the dsgrid_params man page.

## Access

To use DSSETC, load the NCAR Graphics library ngmath.

## See Also

dsgrid, dsgrid_params, dsgrid2s, dsgrid3s, dsgrid2d, dsgrid3d, dspnt2s, dspnt2d, dspnt3s, dspnt3d dsgetc.

Complete documentation for Dsgrid is available at URL  
[http://ngwww.ucar.edu/ngdoc/ng/ngmath/dsgrid/dshome.html](http://ngwww.ucar.edu/ngdoc/ng/ngmath/dsgrid/dshome.html)

## Copyright

Copyright © 2000  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.
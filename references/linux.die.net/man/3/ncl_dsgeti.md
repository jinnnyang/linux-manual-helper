---
title: ncl_dsgeti(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_dsgeti"
---

# ncl_dsgeti(3) - Linux man page

## Name

DSGETI - Gets the value of an internal parameter of type INTEGER.

## Synopsis

CALL DSGETI (PNAM, CVAL);

## Description

PNAM

A character string that specifies the name of the parameter to get. The name must appear as the first three characters of the string.

CVAL

An INTEGER variable that is the name of the variable into which the value of the internal parameter specified by PNAM is to be retrieved.

## Usage

This function allows you to get the current value of Dsgrid parameters. For a complete list of parameters available in this utility, see the dsgrid_params man page.

## Access

To use DSGETI, load the NCAR Graphics library ngmath.

## See Also

dsgrid, dsgrid_params, dsgrid2s, dsgrid3s, dsgrid2d, dsgrid3d, dspnt2s, dspnt2d, dspnt3s, dspnt3d dsseti.

Complete documentation for Dsgrid is available at URL  
[http://ngwww.ucar.edu/ngdoc/ng/ngmath/dsgrid/dshome.html](http://ngwww.ucar.edu/ngdoc/ng/ngmath/dsgrid/dshome.html)

## Copyright

Copyright © 2000  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.
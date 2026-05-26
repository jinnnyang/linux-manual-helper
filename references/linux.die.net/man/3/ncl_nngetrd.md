---
title: ncl_nngetrd(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_nngetrd"
---

# ncl_nngetrd(3) - Linux man page

## Name

NNGETRD - Retrieves the value of an internal parameter of type DOUBLE PRECISION.

## Synopsis

CALL NNGETRD (PNAM,DVAL)

## Description

PNAM

A character string that specifies the name of the parameter to get. The name must appear as the first three characters of the string.

DVAL

A DOUBLE PRECISION variable that is the name of the variable into which the value of the internal parameter specified by PNAM is to be retrieved.

## Usage

This routine allows you to retrieve the current value of Natgrid parameters. For a complete list of parameters available in this utility, see the natgrid_params man page.

## Access

To use NNGETRD, load the NCAR Graphics library ngmath.

## See Also

natgrid, natgrid_params, natgridd, nnsetrd.

Complete documentation for Natgrid is available at URL  
[http://ngwww.ucar.edu/ngdoc/ng/ngmath/natgrid/nnhome.html](http://ngwww.ucar.edu/ngdoc/ng/ngmath/natgrid/nnhome.html)

## Copyright

Copyright © 2000  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.
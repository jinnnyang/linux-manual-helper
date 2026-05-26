---
title: ncl_nngetr(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_nngetr"
---

# ncl_nngetr(3) - Linux man page

## Name

NNGETR - Retrieves the value of an internal parameter of type REAL.

## Synopsis

CALL NNGETR (PNAM,RVAL)

## Description

PNAM

A character string that specifies the name of the parameter to get. The name must appear as the first three characters of the string.

RVAL

A REAL variable that is the name of the variable into which the value of the internal parameter specified by PNAM is to be retrieved.

## Usage

This routine allows you to retrieve the current value of Natgrid parameters. For a complete list of parameters available in this utility, see the natgrid_params man page.

## Access

To use NNGETR, load the NCAR Graphics library ngmath.

## See Also

natgrid, natgrid_params, natgrids, nnsetr.

Complete documentation for Natgrid is available at URL  
[http://ngwww.ucar.edu/ngdoc/ng/ngmath/natgrid/nnhome.html](http://ngwww.ucar.edu/ngdoc/ng/ngmath/natgrid/nnhome.html)

## Copyright

Copyright © 2000  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.
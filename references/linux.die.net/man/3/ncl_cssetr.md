---
title: ncl_cssetr(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_cssetr"
---

# ncl_cssetr(3) - Linux man page

## Name

CSSETR - Sets the value of an internal parameter of type REAL for the Cssgrid package.

## Synopsis

CALL CSSETR (PNAM,RVAL)

## Description

PNAM

A character string that specifies the name of the parameter to be set.

RVAL

A REAL value that is the value to be assigned to the internal parameter specified by PNAM.

## Usage

This routine allows you to set the current value of Cssgrid parameters. For a complete list of parameters available in this utility, see the cssgrid_params man page.

## Access

To use CSSETR, load the NCAR Graphics library ngmath.

## See Also

css_overview, cssgrid, cssgrid_params, csgetr.

Complete documentation for Cssgrid is available at URL  
[http://ngwww.ucar.edu/ngdoc/ng/ngmath/cssgrid/csshome.html](http://ngwww.ucar.edu/ngdoc/ng/ngmath/cssgrid/csshome.html)

## Copyright

Copyright © 2000  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.
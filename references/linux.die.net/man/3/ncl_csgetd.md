---
title: ncl_csgetd(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_csgetd"
---

# ncl_csgetd(3) - Linux man page

## Name

CSGETD - Retrieves the value of an internal parameter of type DOUBLE PRECISION.

## Synopsis

CALL CSGETD (PNAM,DVAL)

## Description

PNAM

A character string that specifies the name of the parameter to get. The name must appear as the first three characters of the string.

DVAL

A DOUBLE PRECISION variable that is the name of the variable into which the value of the internal parameter specified by PNAM is to be retrieved.

## Usage

This routine allows you to retrieve the current value of Cssgrid parameters. For a complete list of parameters available in this utility, see the cssgrid_params man page.

## Access

To use CSGETD, load the NCAR Graphics library ngmath.

## See Also

css_overview, cssgrid, cssgrid_params, cssetd.

Complete documentation for Cssgrid is available at URL  
[http://ngwww.ucar.edu/ngdoc/ng/ngmath/cssgrid/csshome.html](http://ngwww.ucar.edu/ngdoc/ng/ngmath/cssgrid/csshome.html)

## Copyright

Copyright © 2000  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.
---
title: "ncl_c_cssetd(3): set double valued parameters - Linux man page"
source: "https://linux.die.net/man/3/ncl_c_cssetd"
---

# ncl_c_cssetd(3) - Linux man page

## Name

c_cssetd - set double valued parameters

## Function Prototype

void c_cssetd(char *, double);

## Synopsis

void c_cssetd(pnam, dval);

## Description

pnam
: A string that specifies the name of the parameter to be set.

dval
: A double value to be assigned to the internal parameter specified by pnam.

## Usage

This routine allows you to set the current value of Cssgrid parameters. For a complete list of parameters available in this utility, see the csgrid_params man page.

## Access

To use c_cssetd, load the NCAR Graphics library ngmath.

## See Also

c_csgrid, c_cssetr, c_csgetd, csgrid_params.

Complete documentation for Cssgrid is available at URL  
[http://ngwww.ucar.edu/ngdoc/ng/ngmath/csgrid/cshome.html](http://ngwww.ucar.edu/ngdoc/ng/ngmath/csgrid/cshome.html)

## Copyright

Copyright © 2000  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.
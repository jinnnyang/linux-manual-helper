---
title: ncl_c_csgetr(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_c_csgetr"
---

# ncl_c_csgetr(3) - Linux man page

## Name

c_csgetr - Retrieves the value of an internal parameter of type float.

## Function Prototype

void c_csgetr(char *, float *);

## Synopsis

c_csgetr (pnam,rval)

## Description

pnam

A string that specifies the name of the parameter to get. The name must appear as the first three characters of the string.

rval

*rval will be the value currently assigned to the control parameter whose name is pointed to by pnam.

## Usage

This routine allows you to retrieve the current value of Cssgrid parameters. For a complete list of parameters available in this utility, see the csgrid_params man page.

## Access

To use c_csgetr, load the NCAR Graphics library ngmath.

## See Also

c_csgrid, csgrid_params, c_cssetr.

Complete documentation for Cssgrid is available at URL  
[http://ngwww.ucar.edu/ngdoc/ng/ngmath/csgrid/cshome.html](http://ngwww.ucar.edu/ngdoc/ng/ngmath/csgrid/cshome.html)

## Copyright

Copyright © 2000  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.
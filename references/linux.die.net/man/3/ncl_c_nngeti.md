---
title: ncl_c_nngeti(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_c_nngeti"
---

# ncl_c_nngeti(3) - Linux man page

## Name

c_nngeti - Retrieves the value of an internal parameter of type int.

## Function Prototype

void c_nngeti(char *, int *);

## Synopsis

c_nngeti (pnam,ival)

## Description

pnam

A string that specifies the name of the parameter to get. The name must appear as the first three characters of the string.

ival

*ival will be the value currently assigned to the control parameter whose name is pointed to by pnam.

## Usage

This routine allows you to retrieve the current value of Natgrid parameters. For a complete list of parameters available in this utility, see the natgrid_params man page.

## Access

To use c_nngeti, load the NCAR Graphics library ngmath.

## See Also

natgrid, natgrid_params, c_natgrids, c_nnseti.

Complete documentation for Natgrid is available at URL  
[http://ngwww.ucar.edu/ngdoc/ng/ngmath/natgrid/nnhome.html](http://ngwww.ucar.edu/ngdoc/ng/ngmath/natgrid/nnhome.html)

## Copyright

Copyright © 2000  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.
---
title: ncl_nnseti(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_nnseti"
---

# ncl_nnseti(3) - Linux man page

## Name

NNSETI - Sets the value of an internal parameter of type INTEGER.

## Synopsis

CALL NNSETI (PNAM,IVAL)

## Description

PNAM

A character string that specifies the name of the parameter to be set.

IVAL

An INTEGER value that is the value to be assigned to the internal parameter specified by PNAM.

## Usage

This routine allows you to set the current value of Natgrid parameters. For a complete list of parameters available in this utility, see the natgrid_params man page.

## Access

To use NNSETI, load the NCAR Graphics library ngmath.

## See Also

natgrid, natgrid_params, natgrids, nngeti.

Complete documentation for Natgrid is available at URL  
[http://ngwww.ucar.edu/ngdoc/ng/ngmath/natgrid/nnhome.html](http://ngwww.ucar.edu/ngdoc/ng/ngmath/natgrid/nnhome.html)

## Copyright

Copyright © 2000  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.
---
title: ncl_shseti(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_shseti"
---

# ncl_shseti(3) - Linux man page

## Name

SHSETI - Sets the value of an internal parameter of type INTEGER.

## Synopsis

CALL SHSETI (PNAM,IVAL)

## Description

PNAM

A character string that specifies the name of the parameter to be set.

IVAL

An INTEGER value that is the value to be assigned to the internal parameter specified by PNAM.

## Usage

This routine allows you to set the current value of Shgrid parameters. For a complete list of parameters available in this utility, see the shgrid_params man page.

## Access

To use SHSETI, load the NCAR Graphics library ngmath.

## See Also

shgrid, shgrid_params, shgeti, shgetnp.

Complete documentation for Shgrid is available at URL  
[http://ngwww.ucar.edu/ngdoc/ng/ngmath/shgrid/shhome.html](http://ngwww.ucar.edu/ngdoc/ng/ngmath/shgrid/shhome.html)

## Copyright

Copyright © 2000  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.
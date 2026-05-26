---
title: ncl_c_nngetaspectd(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_c_nngetaspectd"
---

# ncl_c_nngetaspectd(3) - Linux man page

## Name

c_nngetaspectd - retrieve a double precision aspect at a specified coordinate.

## Function Prototype

void c_nngetaspectd(int, int, double *, int *);

## Synopsis

c_nngetaspectd (row, column, aspect, ier);

## Description

row

A subscript indexing the first dimensioned variable in the 2D grid array returned from the most recent call to c_natgridd.

column

A subscript indexing the second dimensioned variable in the 2D grid array returned from the most recent call to c_natgridd.

aspect

*aspect is the aspect at the grid point z[i,j], where z is the output grid in the most recent call to c_natgridd.

ier

An error value. If *ier is 0, then no errors were detected. If *ier is non-zero, then refer to the man page for natgrid_errors for details.

## Usage

This routine allows you to retrieve the current value of Natgrid parameters. For a complete list of parameters available in this utility, see the natgrid_params man page.

## Access

To use c_nngetaspectd, load the NCAR Graphics library ngmath.

## See Also

natgrid, natgrid_params, c_natgridd, c_nngetsloped.

Complete documentation for Natgrid is available at URL  
[http://ngwww.ucar.edu/ngdoc/ng/ngmath/natgrid/nnhome.html](http://ngwww.ucar.edu/ngdoc/ng/ngmath/natgrid/nnhome.html)

## Copyright

Copyright © 2000  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.
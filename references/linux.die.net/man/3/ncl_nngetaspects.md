---
title: ncl_nngetaspects(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_nngetaspects"
---

# ncl_nngetaspects(3) - Linux man page

## Name

NNGETASPECTS - retrieve the aspect at a specified coordinate.

## Synopsis

CALL NNGETASPECTS (I,J,ASPECT,IER)

## Description

I
: (Integer, Input) - A subscript indexing the first dimensioned variable in the output grid of the most recent call to NATGRIDS.

J
: (Integer, Input) - A subscript indexing the second dimensioned variable in the output grid of the most recent call to NATGRIDS.

ASPECT
: (Real, Output) - The slope at the grid point Z(I,J), where Z is the output grid in the most recent call to NATGRIDS.

IER
: (Integer, Output) - An error return value. If IER is returned as 0, then no errors were detected. If IER is non-zero, then refer to the man page for natgrid_errors for details.

## Access

To use NNGETASPECTS, load the NCAR Graphics library ngmath.

## See Also

natgrids, natgrid_parameters.

Complete documentation for Natgrid is available at URL  
[http://ngwww.ucar.edu/ngdoc/ng/ngmath/natgrid/nnhome.html](http://ngwww.ucar.edu/ngdoc/ng/ngmath/natgrid/nnhome.html)

## Copyright

Copyright © 2000  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.
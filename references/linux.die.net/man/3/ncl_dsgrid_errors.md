---
title: ncl_dsgrid_errors(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_dsgrid_errors"
---

# ncl_dsgrid_errors(3) - Linux man page

## Name

dsgrid_errors - This document briefly describes all the errors reported from Dsgrid.

## Description

Each entry below includes the error number and its meaning.

1

Error number out of range.

2

Insufficient data in gridded region to triangulate.

3

Array dimension out of range.

4

Parameter name not known.

5

Cannot open error file.

6

Error allocating memory for input points.

7

Fortran DOUBLE PRECISION entries are not supported on UNICOS.

9

Error allocating memory for array of distances between input points.

10

Error allocating memory for weights.

11

Error allocating memory for distance ordering vector.

12

Error allocating memory for output array.

13

Number of input points must be greater than 2.

14

No original data values within the specified distance - interpolated value set to missing value flag.

## See Also

dsgrid, dsgrid_params, dsgrid2s, dsgrid3s, dsgrid2d, dsgrid3d, dspnt2s, dspnt2d, dspnt3s, dspnt3d

Complete documentation for Dsgrid is available at URL  
[http://ngwww.ucar.edu/ngdoc/ng/ngmath/dsgrid/dshome.html](http://ngwww.ucar.edu/ngdoc/ng/ngmath/dsgrid/dshome.html)

## Copyright

Copyright © 2000  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.
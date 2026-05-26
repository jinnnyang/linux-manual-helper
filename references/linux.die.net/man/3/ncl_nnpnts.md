---
title: ncl_nnpnts(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_nnpnts"
---

# ncl_nnpnts(3) - Linux man page

## Name

NNPNTS- Interpolate at a single point

## Synopsis

CALL NNPNTS (X, Y, Z)

## Description

X
: (Real, Input) - The X coordinate of the point where interpolation is desired.

Y
: (Real, Input) - The Y coordinate of the point where interpolation is desired.

Z
: (Real, Output) - The interpolated functional value at the point (X,Y).

## Usage

This subroutine is called when you want to interpolate at an individal point. NNPNTINITS must be called prior to calling NNPNTS. NNPNTEND must be called to terminate single point mode.

## Access

To use NNPNTS, load the NCAR Graphics library ngmath.

## See Also

natgrid, natgrid_params, natgrids, nnpntinits, nnpntend.

Complete documentation for Natgrid is available at URL  
[http://ngwww.ucar.edu/ngdoc/ng/ngmath/natgrid/nnhome.html](http://ngwww.ucar.edu/ngdoc/ng/ngmath/natgrid/nnhome.html)

## Copyright

Copyright © 2000  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.
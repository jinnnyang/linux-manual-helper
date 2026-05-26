---
title: ncl_csc2s(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_csc2s"
---

# ncl_csc2s(3) - Linux man page

## Name

CSC2S - convert from Cartesian to lat/lon coordinates

## Synopsis

CALL CSC2S (N, X, Y, Z, RLAT, RLON)

## Description

N
: (integer, input) The number of coordinates to convert.

X,Y,Z
: (real, input) The Cartesian coordinates of the input points.

RLAT
: (real, output) The latitudes of the output coordinates, in degrees.

RLON
: (real, output) The longitudes of the output coordinates, in degrees.

## Usage

CSC2S is called to find equivalent latitude and longitude coordinates to specified Cartesian coordinates on the unit sphere. The coordinate (1.,0.,0.) is mapped to the latitude/longitude coordinate (0.,0.). The latitude/longitude coordinates are returned in degrees.

## Access

To use CSC2S, load the NCAR Graphics library ngmath.

## See Also

css_overview, cssgrid, css2c.

Complete documentation for Cssgrid is available at URL  
[http://ngwww.ucar.edu/ngdoc/ng/ngmath/cssgrid/csshome.html](http://ngwww.ucar.edu/ngdoc/ng/ngmath/cssgrid/csshome.html)

## Copyright

Copyright © 2000  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.
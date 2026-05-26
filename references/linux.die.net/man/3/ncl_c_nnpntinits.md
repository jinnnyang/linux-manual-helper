---
title: "ncl_c_nnpntinits(3): Enter single point mode - Linux man page"
source: "https://linux.die.net/man/3/ncl_c_nnpntinits"
---

# ncl_c_nnpntinits(3) - Linux man page

## Name

c_nnpntinits - Enter single point mode

## Function Prototype

void c_nnpntinits(int, float [], float [], float []);

## Synopsis

void c_nnpntinits (npnts, x, y, z);

## Description

npnts

The number of input data points. (npnts > 2)

x

An array of size npnts containing the X coordinates of the input data points.

y

An array of size npnts containing the Y coordinates of the input data points.

z

An array of size npnts containing the functional values of the input data points. That is, z[n] is the value of the input function at coordinate (x[n],y[n]), for 0 <= n < npnts.

## Usage

This function is invoked when you want to interpolate at individal points. It is an initialization routine that sets up some internal variables and does this initial triangulation. To actually do the interplation, use function c_nnpnts. To terminate single point mode, use the function c_nnpntend.

## Access

To use c_nnpntinits, load the NCAR Graphics library ngmath.

## See Also

natgrid, natgrid_params, c_natgrids, c_nnpnts, c_nnpntend.

Complete documentation for Natgrid is available at URL  
[http://ngwww.ucar.edu/ngdoc/ng/ngmath/natgrid/nnhome.html](http://ngwww.ucar.edu/ngdoc/ng/ngmath/natgrid/nnhome.html)

## Copyright

Copyright © 2000  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.
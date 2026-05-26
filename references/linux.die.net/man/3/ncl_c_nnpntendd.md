---
title: "ncl_c_nnpntendd(3): exit single point mode - Linux man page"
source: "https://linux.die.net/man/3/ncl_c_nnpntendd"
---

# ncl_c_nnpntendd(3) - Linux man page

## Name

c_nnpntendd - exit single point mode

## Function Prototype

void c_nnpntendd();

## Synopsis

void c_nnpntendd();

## Usage

This function terminates single point mode. It should be called after entering single point mode using c_nnpntinitd and interpolating at individual points with c_nnpntd.

## Access

To use c_nnpntendd, load the NCAR Graphics library ngmath.

## See Also

natgrid, natgrid_params, c_natgridd, c_nnpntinitd, c_nnpntd.

Complete documentation for Natgrid is available at URL  
[http://ngwww.ucar.edu/ngdoc/ng/ngmath/natgrid/nnhome.html](http://ngwww.ucar.edu/ngdoc/ng/ngmath/natgrid/nnhome.html)

## Copyright

Copyright © 2000  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.
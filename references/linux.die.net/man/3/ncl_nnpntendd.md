---
title: ncl_nnpntendd(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_nnpntendd"
---

# ncl_nnpntendd(3) - Linux man page

## Name

NNPNTENDD - terminate interpolation in single point mode

## Synopsis

CALL NNPNTENDD ()

## Usage

This subroutine terminates single point mode. It should be called after entering single point mode using NNPNTINITD and interpolating at individual points with NNPNTD.

## Access

To use NNPNTENDD, load the NCAR Graphics library ngmath.

## See Also

natgrid_params, natgridd, nnpntinitd, nnpntd.

Complete documentation for Natgrid is available at URL  
[http://ngwww.ucar.edu/ngdoc/ng/ngmath/natgrid/nnhome.html](http://ngwww.ucar.edu/ngdoc/ng/ngmath/natgrid/nnhome.html)

## Copyright

Copyright © 2000  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.
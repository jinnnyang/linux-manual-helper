---
title: ncl_shgrid_params(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_shgrid_params"
---

# ncl_shgrid_params(3) - Linux man page

## Name

shgrid_params - This document briefly describes all the internal parameters of Shgrid.

## Description

Each entry below includes the name of a parameter, its Fortran type (use the obvious equivalents for C), its default value, and a short description of the parameter.

'NCL' - Integer - (N/3)**(1/3)
: Granularity of 3-D cell grid

'NFL' - Integer - 32
: Number of input data values within the sphere of influence.

'NLS' - Integer - 17
: Nouber of data values used in the least squares fit.

## See Also

shgrid, shseti, shgeti, shsetnp, c_shgrid, c_shseti, c_shseti, c_shgetnp.

Complete documentation for Shgrid is available at URL  
[http://ngwww.ucar.edu/ngdoc/ng/ngmath/shgrid/shhome.html](http://ngwww.ucar.edu/ngdoc/ng/ngmath/shgrid/shhome.html)

## Copyright

Copyright © 2000  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.
---
title: ncl_wmap(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_wmap"
---

# ncl_wmap(3) - Linux man page

## Name

Wmap - A Package for Producing Daily Weather Maps and Plotting Station Model Data

## Synopsis

WMBARB - Plots wind barbs.

WMDFLT - Returns all values of all internal parameters to their defaults.

WMDRFT - Draws weather fronts.

WMDRRG - Draws weather regions (indicating "snow", "rain", etc.) or regions of solid color indicating temperature regions.

WMGETC - Retrieves the character value of a specified internal parameter.

WMGETI - Retrieves the integer value of a specified internal parameter.

WMGETR - Retrieves the real value of a specified internal parameter.

WMLABC - Plots city names and daily hi/lows.

WMLABS - Plots special symbols and daily weather icons.

WMLABT - Plots regional temperature labels.

WMLABW - Plots regional weather labels.

WMLGND - Plots weather map legends.

WMSETC - Gives a new character value to a specified internal parameter.

WMSETI - Gives a new integer value to a specified internal parameter.

WMSETR - Gives a new real value to a specified internal parameter.

WMSTNM - Plots station model data.

## C-binding Synopsis

#include <ncarg/ncargC.h>

c_wmbarb  
c_wmdflt  
c_wmdrft  
c_wmdrrg  
c_wmgetc  
c_wmgeti  
c_wmgetr  
c_wmlabc  
c_wmlabs  
c_wmlabt  
c_wmlabw  
c_wmlgnd  
c_wmsetc  
c_wmseti  
c_wmsetr  
c_wmstnm

## Access

To use Wmap Fortran or C entries, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## See Also

Online: wmap_params, wmbarb, wmdflt, wmdrft, wmdrrg, wmgetc, wmgeti, wmgetr, wmlabc, wmlabs, wmlabt, wmlabw, wmlgnd, wmsetc, wmseti, wmsetr, wmstnm, ncarg_cbind.

Hardcopy: WMAP - A Package for Producing Daily Weather Maps and Plotting Station Model Data

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
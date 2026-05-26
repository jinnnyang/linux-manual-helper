---
title: ncl_wmdflt(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_wmdflt"
---

# ncl_wmdflt(3) - Linux man page

## Name

WMDFLT - returns all values of internal parameters in the Wmap package to their default values.

## Synopsis

CALL WMDFLT ()

## C-binding Synopsis

#include <ncarg/gks.h>

void c_wmdflt()

## Usage

All values of all internal parameters are returned to their default values. See the man page for wmap_params for default values.

## Access

To use WMDFLT or c_wmdflt, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## See Also

Online: wmap, wmdflt, wmgetc, wmgeti, wmgetr, wmlabs, wmsetc, wmseti, wmsetr, wmap_params

Hardcopy: WMAP - A Package for Producing Daily Weather Maps and Plotting Station Model Data

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
---
title: ncl_wmsetr(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_wmsetr"
---

# ncl_wmsetr(3) - Linux man page

## Name

WMSETR - Sets the value of an internal parameter of type REAL.

## Synopsis

CALL WMSETR (PNAM,RVAL)

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_wmsetr (char *pnam, real rval)

## Description

PNAM

(an input constant or variable of type CHARACTER) specifies the name of the parameter to be set. The name must appear as the first three characters of the string.

RVAL

(an input expression of type REAL) is the value to be assigned to the internal parameter specified by PNAM.

## C-binding Description

The C-binding argument descriptions are the same as the FORTRAN argument descriptions.

## Usage

This routine allows you to set the current value of Wmap parameters. For a complete list of parameters available in this utility, see the wmap_params man page.

## Access

To use WMSETR or c_wmsetr, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## See Also

Online: wmap, wmdflt, wmgetc, wmgeti, wmgetr, wmlabs, wmsetc, wmseti, wmap_params

Hardcopy: WMAP - A Package for Producing Daily Weather Maps and Plotting Station Model Data

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
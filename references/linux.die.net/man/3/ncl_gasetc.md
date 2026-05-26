---
title: ncl_gasetc(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_gasetc"
---

# ncl_gasetc(3) - Linux man page

## Name

GASETC - Gives a new value to a specified internal parameter of type CHARACTER.

## Synopsis

CALL GASETC (PNAM,CVAL)

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_gasetc (char *pnam, char *cval)

## Description

PNAM

(an input constant or variable of type CHARACTER) is a string three or more characters in length, the first three characters of which constitute the name of the internal parameter whose value is to be set.

CVAL

(an input expression of type CHARACTER) is the new value to be given to the internal parameter specified by PNAM.

## C-binding Description

The C-binding argument descriptions are the same as the FORTRAN argument descriptions.

## Usage

This routine allows you to set the current value of Gridall parameters. For a complete list of parameters available in this utility, see the gridall_params man page.

## Access

To use GASETC or c_gasetc, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## Messages

See the gridall man page for a description of all Gridall error messages and/or informational messages.

## See Also

Online: gridall, gridall_params, gacolr, gagetc, gageti, gagetr, gaseti, gasetr, grid, gridal, gridl, halfax, labmod, perim, periml, tick4, ticks ncarg_cbind.

Hardcopy: NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
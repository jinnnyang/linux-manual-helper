---
title: ncl_gasetr(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_gasetr"
---

# ncl_gasetr(3) - Linux man page

## Name

GASETR - Gives a real value to an internal parameter of Gridall.

## Synopsis

CALL GASETR (PNAM,RVAL)

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_gasetr (char *pnam, float rval)

## Description

PNAM

(an input constant or variable of type CHARACTER) is a string three or more characters in length, the first three characters of which constitute the name of the internal parameter whose value is to be set.

RVAL

(an input expression of type REAL) is the new value to be given to the internal parameter specified by PNAM. If the internal parameter is of type INTEGER, the value INT(RVAL) will be given to it.

## C-binding Description

The C-binding argument descriptions are the same as the FORTRAN argument descriptions.

## Usage

This routine allows you to set the current value of Gridall parameters. For a complete list of parameters available in this utility, see the gridall_params man page.

## Access

To use GASETR or c_gasetr, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## Messages

See the gridall man page for a description of all Gridall error messages and/or informational messages.

## See Also

Online: gridall, gridall_params, gacolr, gagetc, gageti, gagetr, gasetc, gaseti, grid, gridal, gridl, halfax, labmod, perim, periml, tick4, ticks, ncarg_cbind.

Hardcopy: NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
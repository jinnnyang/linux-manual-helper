---
title: ncl_lbgeti(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_lbgeti"
---

# ncl_lbgeti(3) - Linux man page

## Name

LBGETI - Retrieves the integer value of an internal parameter of Labelbar.

## Synopsis

CALL LBGETI (PNAM, IVAL)

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_lbgeti (char *pnam, int *ival)

## Description

PNAM

(an input constant or variable of type CHARACTER) is a string three or more characters in length, beginning with one of the six character strings 'CBL', 'CFL', 'CLB', 'WBL', 'WFL', or 'WLB'.

IVAL

(an output variable of type INTEGER) is the name of a variable into which the value of the parameter specified by PNAM is to be retrieved. If the internal parameter is of type REAL and has the value "r", " **INT** (r)" will be returned in IVAL.

## C-binding Description

The C-binding argument descriptions are the same as the FORTRAN argument descriptions.

## Usage

This routine allows you to retrieve the current value of Labelbar parameters. For a complete list of parameters available in this utility, see the labelbar_params man page.

## Access

To use LBGETI or c_lbgeti, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## Messages

See the labelbar man page for a description of all Labelbar error messages and/or informational messages.

## See Also

Online: labelbar, labelbar_params, lbfill, lbgetr, lblbar, lbseti, lbsetr, ncarg_cbind

Hardcopy: NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
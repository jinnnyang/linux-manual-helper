---
title: "ncl_eprin(3): Prints current error message - Linux man page"
source: "https://linux.die.net/man/3/ncl_eprin"
---

# ncl_eprin(3) - Linux man page

## Name

EPRIN - Prints the current error message.

## Synopsis

CALL EPRIN

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_eprin()

## Description

If SETER's internal error flag is non-zero, the FORTRAN statement "CALL EPRIN" prints the remembered error message associated with the non-zero value. Otherwise, EPRIN does nothing.

EPRIN has no arguments.

## C-binding Description

The C-binding argument descriptions are the same as the FORTRAN argument descriptions.

## Examples

Use the ncargex command to see the following relevant examples: tseter, arex02.

## Access

To use EPRIN or c_eprin, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## See Also

Online: entsr, errof, error_handling, fdum, icfell, icloem, nerro, retsr, semess, seter, ncarg_cbind

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
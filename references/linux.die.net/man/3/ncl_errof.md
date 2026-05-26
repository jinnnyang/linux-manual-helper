---
title: ncl_errof(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_errof"
---

# ncl_errof(3) - Linux man page

## Name

ERROF - Turns off the internal error flag of SETER.

## Synopsis

CALL ERROF

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_errof()

## Description

The FORTRAN statement "CALL ERROF" turns off (zeroes) SETER's internal error flag.

ERROF has no arguments.

## C-binding Description

The C-binding argument descriptions are the same as the FORTRAN argument descriptions.

## Examples

Use the ncargex command to see the following relevant examples: tseter, arex02.

## Access

To use ERROF or c_errof, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## See Also

Online: entsr, eprin, error_handling, fdum, icfell, icloem, nerro, retsr, semess, seter, ncarg_cbind

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
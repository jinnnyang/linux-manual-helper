---
title: ncl_nerro(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_nerro"
---

# ncl_nerro(3) - Linux man page

## Name

NERRO - Referenced by a user to obtain the current value of the internal error flag of SETER.

## Synopsis

NERR=NERRO(NERRF)

## C-binding Synopsis

#include <ncarg/ncargC.h>

c_nerro(int *nerrf)

## Description

The FORTRAN expression "NERRO(NERRF)" has the value of the internal error flag of SETER. If its value is non-zero, this indicates that a prior recoverable error occurred and has not yet been cleared. The argument NERRF is given the same value as the function reference; this is useful in some situations.

The argument of NERRO is as follows:

NERRF

(an output variable of type INTEGER) - Receives the same value that is returned as the value of the function itself.

## C-binding Description

The C-binding argument descriptions are the same as the FORTRAN argument descriptions.

## Examples

Use the ncargex command to see the following relevant examples: tseter, arex02.

## Access

To use nerro or c_nerro, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## See Also

Online: entsr, eprin, errof, error_handling, fdum, icfell, icloem, retsr, semess, seter, ncarg_cbind

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
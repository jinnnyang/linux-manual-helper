---
title: ncl_agbnch(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_agbnch"
---

# ncl_agbnch(3) - Linux man page

## Name

AGBNCH - Provides an easy way to convert binary dash patterns into character dash patterns.

## Synopsis

AGBNCH (IDSH)

## C-binding Synopsis

#include <ncarg/ncargC.h>

char *c_agbnch(int idsh)

## Description

IDSH

(an input expression of type INTEGER) is between 0 and 65535, inclusive.

## C-binding Description

The C-binding argument description is the same as the FORTRAN argument description.

## Access

To use AGBNCH or c_agbnch, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order. To get smoother curves, drawn using spline interpolation, also load libdashsmth.o. Or, you can use the ncargf77 command to compile your program and load the above libraries, then, to get smoother curves, use the -dashsmth option.

## See Also

Online: autograph, agback, agchax, agchcu, agchil, agchnl, agcurv, agdshn, aggetc, aggetf, aggeti, aggetp, aggetr, agpwrt, agrstr, agsave, agsetc, agsetf, agseti, agsetp, agsetr, agstup, agutol, anotat, displa, ezmxy, ezmy, ezxy, ezy

Hardcopy: NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
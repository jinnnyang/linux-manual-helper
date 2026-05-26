---
title: ncl_agdshn(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_agdshn"
---

# ncl_agdshn(3) - Linux man page

## Name

AGDSHN - Provides an easy way to generate the names of parameters in the group 'DASH/PATTERN.', for use in calls to AGSETC and AGGETC.

## Synopsis

AGDSHN (IDSH)

## C-binding Synopsis

#include <ncarg/ncargC.h>

char *c_agdshn (int idsh)

## Description

IDSH

(an input expression of type INTEGER) is between 1 and 26, inclusive.

## C-binding Description

The C-binding argument description is the same as the FORTRAN argument description.

## Usage

This routine generates parameter names for use in calls to other routines. For a complete list of parameters available in this utility, see the autograph_params man page.

## Access

To use AGDSHN or c_agdshn, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order. To get smoother curves, drawn using spline interpolation, also load libdashsmth.o. Or, you can use the ncargf77 command to compile your program and load the above libraries, then, to get smoother curves, use the -dashsmth option.

## See Also

Online: autograph, autograph_params, agback, agbnch, agchax, agchcu, agchil, agchnl, agcurv, aggetc, aggetf, aggeti, aggetp, aggetr, agpwrt, agrstr, agsave, agsetc, agsetf, agseti, agsetp, agsetr, agstup, agutol, anotat, displa, ezmxy, ezmy, ezxy, ezy

Hardcopy: NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
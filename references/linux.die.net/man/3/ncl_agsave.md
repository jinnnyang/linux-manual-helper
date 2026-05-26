---
title: ncl_agsave(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_agsave"
---

# ncl_agsave(3) - Linux man page

## Name

AGSAVE - Saves the current state of Autograph for later restoration by AGRSTR.

## Synopsis

CALL AGSAVE (IFNO)

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_agsave (int ifno)

## Description

IFNO

(an input expression of type INTEGER) is the number of a unit to which a single unformatted record is to be written. It is the user's responsibility to position this unit. AGSAVE does not rewind it, either before or after writing the record.

## C-binding Description

The C-binding argument description is the same as the FORTRAN argument description.

## Usage

This routine saves internal parameter values to a file. For a complete list of parameters available in this utility, see the autograph_params man page.

## Access

To use AGSAVE or c_agsave, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order. To get smoother curves, drawn using spline interpolation, also load libdashsmth.o. Or, you can use the ncargf77 command to compile your program and load the above libraries, then, to get smoother curves, use the -dashsmth option.

## Messages

See the autograph man page for a description of all Autograph error messages and/or informational messages.

## See Also

Online: autograph, autograph_params, agback, agbnch, agchax, agchcu, agchil, agchnl, agcurv, agdshn, aggetc, aggetf, aggeti, aggetp, aggetr, agpwrt, agrstr, agsetc, agsetf, agseti, agsetp, agsetr, agstup, agutol, anotat, displa, ezmxy, ezmy, ezxy, ezy

Hardcopy: NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
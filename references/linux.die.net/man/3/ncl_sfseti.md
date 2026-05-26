---
title: ncl_sfseti(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_sfseti"
---

# ncl_sfseti(3) - Linux man page

## Name

SFSETI - Used to set the current integer value of a specified internal parameter.

## Synopsis

CALL SFSETI (CNP, IVP)

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_sfseti (char *cnp, int ivp)

## Description

CNP

(an input expression of type CHARACTER) is one of the character strings 'AN', 'CH', 'DO', 'SP', or 'TY' (or a longer string beginning with one of these strings), meaning "ANgle", "CHaracter", "DOts", "SPacing", and "TYpe", respectively.

IVP

(an input expression of type INTEGER) is the desired new value of the parameter specified by CNP. This value will be used until the next call resetting it. If the internal parameter is inherently of type REAL, the value "REAL(IVP)" will be given to it.

## C-binding Description

The C-binding argument descriptions are the same as the FORTRAN argument descriptions.

## Usage

This routine allows you to set the current value of Softfill parameters. For a complete list of parameters available in this utility, see the softfill_params man page.

## Examples

Use the ncargex command to see the following relevant example: agex12, cpex01, cpex02, cpex03, cpex04, cpex05, elblba, sfex01, sfex02, vvex01, tlblba, tsoftf, fsfsgfa.

## Access

To use SFSETI or c_sfseti, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## Messages

See the softfill man page for a description of all Softfill error messages and/or informational messages.

## See Also

Online: softfill, softfill_params, sfgetc, sfgeti, sfgetp, sfgetr, sfsetc, sfseti, sfsetp, sfsetr, sfsgfa, sfwrld, ncarg_cbind

Hardcopy: NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.
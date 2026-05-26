---
title: ncl_sfgeti(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_sfgeti"
---

# ncl_sfgeti(3) - Linux man page

## Name

SFGETI - Used to retrieve the current integer value of a specified parameter.

## Synopsis

CALL SFGETI (CNP, IVP)

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_sfgeti (char *cnp, int *ivp)

## Description

CNP

(an input expression of type CHARACTER) is one of the character strings 'AN', 'CH', 'DO', 'SP', or 'TY' (or a longer string beginning with one of these strings), meaning "ANgle", "CHaracter", "DOts", "SPacing", and "TYpe", respectively.

IVP

(an output variable of type INTEGER) is the name of a variable into which the value of the parameter specified by CNP is to be retrieved. If the internal parameter is inherently a real value "r", " **INT** (r)" will be returned as the value of IVP.

## C-binding Description

The C-binding argument descriptions are the same as the FORTRAN argument descriptions.

## Usage

This routine allows you to retrieve the current integer value of Softfill parameters. For a complete list of parameters available in this utility, see the softfill_params man page.

## Access

To use SFGETI or c_sfgeti, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## Messages

See the softfill man page for a description of all Softfill error messages and/or informational messages.

## See Also

Online: softfill, softfill_params, sfgetc, sfgetp, sfgetr, sfsetc, sfseti, sfsetp, sfsetr, sfsgfa, sfwrld, ncarg_cbind

Hardcopy: NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.
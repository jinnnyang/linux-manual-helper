---
title: ncl_idgeti(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_idgeti"
---

# ncl_idgeti(3) - Linux man page

## Name

IDGETI - Retrieves the integer value of a Bivar parameter.

## Synopsis

CALL IDGETI (PNAM,IVAL)

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_idgeti (char *pnam, int *ival)

## Description

PNAM

(an input constant or variable of type CHARACTER) - The name of the parameter that you want to retrieve. The character string can be of any length, but only the first two characters of it will be examined.

IVAL

(an output variable of type INTEGER) - An integer variable to receive the desired parameter value. If the internal parameter is of type INTEGER and has the value "i", IVAL will be given the value "i"; if the internal parameter is of type REAL and has the value "r", IVAL will be given the value " **INT** (r)".

## C-binding Description

The C-binding argument descriptions are the same as the FORTRAN argument descriptions.

## Usage

This routine allows you to retrieve the current value of Bivar parameters. For a complete list of parameters available in this utility, see the bivar_params man page.

## Access

To use IDGETI or c_idgeti, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## Messages

See the bivar man page for a description of all Bivar error messages and/or informational messages.

## See Also

Online: bivar, bivar_params, idbvip, idsfft, idpltr, idgetr, idseti, idsetr, ncarg_cbind

Hardcopy: NCAR Graphics Contouring and Mapping Tutorial; NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
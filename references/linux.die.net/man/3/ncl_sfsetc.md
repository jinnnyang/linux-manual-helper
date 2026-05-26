---
title: ncl_sfsetc(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_sfsetc"
---

# ncl_sfsetc(3) - Linux man page

## Name

SFSETC - Used to set the character value of a specified internal parameter.

## Synopsis

CALL SFSETC (CNP, CVP)

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_sfsetc (char *cnp, char *cvp)

## Description

CNP

(an input expression of type CHARACTER) is the name of an internal parameter of SOFTFILL. Currently, the only legal value is 'CH' (or any longer string beginning with 'CH'), which stands for "CHaracter".

CVP

(an input expression of type CHARACTER) is the desired new value of the parameter specified by CNP. This value will be used until the next call resetting it.

## C-binding Description

The C-binding argument descriptions are the same as the FORTRAN argument descriptions.

## Usage

This routine allows you to set the current value of Softfill parameters. For a complete list of parameters available in this utility, see the softfill_params man page.

## Examples

Use the ncargex command to see the following relevant examples: sfex01, tsoftf.

## Access

To use SFSETC or c_sfsetc, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## Messages

See the softfill man page for a description of all Softfill error messages and/or informational messages.

## See Also

Online: softfill, softfill_params, sfgetc, sfgeti, sfgetp, sfgetr, sfseti, sfsetp, sfsetr, sfsgfa, sfwrld, ncarg_cbind

Hardcopy: NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.
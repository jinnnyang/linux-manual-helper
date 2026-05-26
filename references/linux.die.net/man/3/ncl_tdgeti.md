---
title: ncl_tdgeti(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_tdgeti"
---

# ncl_tdgeti(3) - Linux man page

## Name

TDGETI - Retrieves the integer value of a Tdpack parameter.

## Synopsis

CALL TDGETI (PNAM,IVAL)

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_tdgeti (char *pnam, int *ival)

## Description

The arguments of TDGETI are as follows:

PNAM

(an input constant or variable of type CHARACTER) - The name of the parameter that you want to retrieve. The character string can be of any length, but only the first three characters of it will be examined.

IVAL

(an output variable of type INTEGER) - An integer variable to receive the desired parameter value. If the internal parameter is of type INTEGER and has the value "i", IVAL will be given the value "i"; if the internal parameter is of type REAL and has the value "r", IVAL will be given the value " **INT** (r)".

## C-binding Description

The C-binding argument descriptions are the same as the FORTRAN argument descriptions.

## Usage

This routine allows you to retrieve the current value of Tdpack parameters. For a complete list of parameters available in this utility, see the "tdpack_params" man page.

## Access

To use TDGETI or c_tdgeti, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## Messages

See the "tdpack" man page for a description of all Tdpack error messages and/or informational messages.

## See Also

Online: tdclrs, tdctri, tddtri, tdgetr, tdgrds, tdgrid, tdgtrs, tdinit, tditri, tdlbla, tdlbls, tdline, tdlnpa, tdmtri, tdotri, tdpack, tdpack_params, tdpara, tdplch, tdprpa, tdprpi, tdprpt, tdseti, tdsetr, tdsort, tdstri, tdstrs

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
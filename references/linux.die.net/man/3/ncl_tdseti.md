---
title: ncl_tdseti(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_tdseti"
---

# ncl_tdseti(3) - Linux man page

## Name

TDSETI - Provides a new integer value for a Tdpack parameter.

## Synopsis

CALL TDSETI (PNAM,IVAL)

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_tdseti (char *pnam, int ival)

## Description

The arguments of TDSETI are as follows:

PNAM

(an input constant or variable of type CHARACTER) - The name of the parameter that you want to set. The character string can be of any length, but only the first three characters of it will be examined.

IVAL

(an input expression of type INTEGER) - The integer value you select for the parameter. If the parameter is of type INTEGER, it will be given the value IVAL; if is is of type REAL, it will be given the value REAL(IVAL).

## C-binding Description

The C-binding argument descriptions are the same as the FORTRAN argument descriptions.

## Usage

This routine allows you to set the current value of Tdpack parameters. For a complete list of parameters available in this utility, see the "tdpack_params" man page.

## Access

To use TDSETI or c_tdseti, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## Messages

See the "tdpack" man page for a description of all Tdpack error messages and/or informational messages.

## See Also

Online: tdclrs, tdctri, tddtri, tdgeti, tdgetr, tdgrds, tdgrid, tdgtrs, tdinit, tditri, tdlbla, tdlbls, tdline, tdlnpa, tdmtri, tdotri, tdpack, tdpack_params, tdpara, tdplch, tdprpa, tdprpi, tdprpt, tdsetr, tdsort, tdstri, tdstrs

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
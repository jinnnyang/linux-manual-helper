---
title: ncl_vvrset(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_vvrset"
---

# ncl_vvrset(3) - Linux man page

## Name

VVRSET - Resets all parameters to their initial default values.

## Synopsis

CALL VVRSET

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_vvrset( void )

## Description

None.

## Usage

This routine resets all Vectors parameters to their default values. For a complete list of the parameters affected and their default values, see the vectors_params man page.

## Access

To use VVRSET or c_vvrset, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## See Also

Online: vectors, vectors_params, vvectr, vvgetc, vvgeti, vvgetr, vvinit, vvsetc, vvseti, vvsetr, vvudmv, vvumxy, ncarg_cbind.

Hardcopy: NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
---
title: ncl_strset(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_strset"
---

# ncl_strset(3) - Linux man page

## Name

STRSET - Resets all parameters to their initial default values.

## Synopsis

CALL STRSET

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_strset(void)

## Description

None.

## C-binding Description

None.

## Usage

This routine resets all Streamlines parameters to their default values. For a complete list of the parameters affected and their default values, see the vectors_params man page.

## Access

To use STRSET or c_strset, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## See Also

Online: stgetc, stgeti, stgetr, stinit, stream, streamlines, streamlines_params, stsetc, stseti, stsetr, stuixy, stumsl, stumta, stumxy, ncarg_cbind.

Hardcopy: NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
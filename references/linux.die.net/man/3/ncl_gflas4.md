---
title: ncl_gflas4(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_gflas4"
---

# ncl_gflas4(3) - Linux man page

## Name

GFLAS4 - Allows you to access a disk file of plotting instructions, generated with a GFLAS1 and GFLAS2 sequence in a previous job, for use in a GFLAS3 call.

## Synopsis

CALL GFLAS4 (IB, FNAME)

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_gflas4 (int ib, char *fname)

## Description

IB

(INTEGER, input) Specifies the identifier to be used for subsequent GFLAS3 calls. This needs to be between 0 and 99 inclusive, just as with the argument IB to GFLAS1.

FNAME

(CHARACTER, input) Specifies the name of the file in which the plotting instructions are stored; FNAME is a FORTRAN character variable specifying the file name of the disk file.

## C-binding Description

The C-binding argument descriptions are the same as the FORTRAN argument descriptions.

## Access

To use GFLAS4 or c_gflas4, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## See Also

Online: gflash, gflas1, gflas2, gflas3, ncarg_cbind.

Hardcopy: NCAR Graphics Contouring and Mapping Tutorial; NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
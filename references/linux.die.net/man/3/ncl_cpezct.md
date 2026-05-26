---
title: ncl_cpezct(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_cpezct"
---

# ncl_cpezct(3) - Linux man page

## Name

CPEZCT - Draws black and white contours with a single call. Simulates the behavior of the old subroutine EZCNTR in Conrec_family; it has the same arguments and will produce similar output.

## Synopsis

CALL CPEZCT (ZDAT,MZDT,NZDT)

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_cpezct (float *zdat, int mzdt, int nzdt)

## Description

ZDAT

(REAL array, dimensioned MZDT x NZDT, input) is the array containing the data to be contoured.

MZDT

(INTEGER, input) is the first dimension of the FORTRAN array ZDAT and of the array of data stored in it.

NZDT

(INTEGER, input) is the second dimension of the FORTRAN array ZDAT and of the array of data stored in it.

## C-binding Description

The C-binding argument descriptions are the same as the FORTRAN argument descriptions with the following exceptions:

z(nzdt,mzdt)
: An n by m data array holding values to be contoured.

mzdt

The second dimension of z.

nzdt

The first dimension of z.

## Usage

The effect of calling CPEZCT will be exactly the same as if you had executed the statements:

CALL CPCNRC (ZDAT,MZDT,MZDT,NZDT,0.,0.,0.,0,0,-682)  
CALL FRAME

See the man page for CPCNRC.

## Examples

Use the ncargex command to see the following relevant examples: ccpezct, cpex09, tconpa.

## Access

To use CPEZCT or c_cpezct, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## See Also

Online: conpack, cpback, cpchcf, cpchcl, cpchhl, cpchil, cpchll, cpcica, cpclam, cpcldm, cpcldr, cpcltr, cpcnrc, cpdrpl, cpgetc, cpgeti, cpgetr, cplbam, cplbdr, cpmpxy, cpmviw, cpmvrw, cppkcl, cppklb, cprect, cprset, cpscae, cpsetc, cpseti, cpsetr, cpsps1, cpsps2, ncarg_cbind

Hardcopy: NCAR Graphics Contouring and Mapping Tutorial

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.
---
title: ncl_mapgtc(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_mapgtc"
---

# ncl_mapgtc(3) - Linux man page

## Name

MAPGTC - Gets the current value of a specified EZMAP parameter of type CHARACTER.

MPGETC is an alternate name for the routine MAPGTC.

## Synopsis

CALL MAPGTC (PNAM,CVAL)

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_mapgtc (char *pnam, char *cval, int len)

## Description

PNAM

(an input expression of type CHARACTER) specifies the name of the parameter to get. Only the first two characters of the string are examined.

CVAL

(an output variable of type CHARACTER) receives the value of the parameter specified by PNAM.

## C-binding Description

The C-binding argument descriptions are the same as the FORTRAN argument descriptions with the following exception:

len

The size of cval as dimensioned in the calling program.

## Usage

This routine allows you to retrieve the current value of EZMAP parameters. For a complete list of parameters available in this utility, see the ezmap_params man page.

## Examples

Use the ncargex command to see the following relevant example: mpex07.

## Access

To use MAPGTC, MPGETC, or c_mapgtc load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## Messages

See the ezmap man page for a description of all EZMAP error messages and/or informational messages.

## See Also

Online: ezmap, ezmap_params, mapaci, mapbla, mapblm, mapdrw, mapeod, mapfst, mapgci, mapgrd, mapgrm, mapgti, mapgtl, mapgtr, mapint, mapiq, mapiqa, mapiqd, mapiqm, mapit, mapita, mapitd, mapitm, maplbl, maplmb, maplot, mappos, maproj, maprs, maprst, mapsav, mapset, mapstc, mapsti, mapstl, mapstr, maptra, maptri, maptrn, mapusr, mapvec, mpchln, mpfnme, mpgetc, mpgeti, mpgetl, mpgetr, mpglty, mpiaty, mpifnb, mpilnb, mpiola, mpiosa, mpipai, mpipan, mpipar, mpisci, mplnam, mplndm, mplndr, mplnri, mpname, mprset, mpsetc, mpseti, mpsetl, mpsetr, supmap, supcon, ncarg_cbind

Hardcopy: NCAR Graphics Contouring and Mapping Tutorial

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
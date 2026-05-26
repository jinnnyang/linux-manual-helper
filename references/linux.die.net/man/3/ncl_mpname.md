---
title: ncl_mpname(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_mpname"
---

# ncl_mpname(3) - Linux man page

## Name

MPNAME - Given the area identifier of one of the areas defined by whatever database was last read by one of the EZMAPB routines MPLNAM, MPLNDM, MPLNDR, and MPLNRI, this function returns the name of the area.

## Synopsis

CHARACTER*64 MPNAME,NAME

NAME=MPNAME(IAIN)

## C-binding Synopsis

#include <ncarg/ncargC.h>

char *c_mpname (int iain)

## Description

IAIN

is an input expression of type INTEGER, specifying the area identifier of a particular area of interest.

## C-binding Description

The C-binding argument description is the same as the FORTRAN argument description.

## Usage

Given the declaration "CHARACTER*64 MPNAME,NAME", the executable statement "NAME=MPNAME(IAIN)" will retrieve in NAME the name of the area with area identifier IAIN. For example, if IMAD is the area identifier of the little island in Lake Superior called "Lake Madeline", then MPNAME(IMAD) = 'Madeline Island (Lake Superior)'.

To get the name of the area, at a specified level, that contains an area with a specified area identifier, use MPNAME in combination with MPIOAR. For example, MPNAME(MPIOAR(IMAD,3)) = 'Conterminous US', and MPNAME(MPIOAR(IMAD,2)) = 'North America'.

## Examples

Use the ncargex command to see the following relevant examples: mpex11, mpex12.

## Access

To use MPNAME or c_mpname, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## See Also

Online: ezmap, ezmap_params, mapaci, mapbla, mapblm, mapdrw, mapeod, mapfst, mapgci, mapgrd, mapgrm, mapgtc, mapgti, mapgtl, mapgtr, mapint, mapiq, mapiqa, mapiqd, mapiqm, mapit, mapita, mapitd, mapitm, maplbl, maplmb, maplot, mappos, maproj, maprs, maprst, mapsav, mapset, mapstc, mapsti, mapstl, mapstr, maptra, maptri, maptrn, mapusr, mapvec, mpchln, mpfnme, mpgetc, mpgeti, mpgetl, mpgetr, mpglty, mpiaty, mpifnb, mpilnb, mpiola, mpiosa, mpipai, mpipan, mpipar, mpisci, mplnam, mplndm, mplndr, mplnri, mprset, mpsetc, mpseti, mpsetl, mpsetr, supmap, supcon, ncarg_cbind

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
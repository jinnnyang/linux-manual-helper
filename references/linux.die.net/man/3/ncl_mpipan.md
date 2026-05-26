---
title: ncl_mpipan(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_mpipan"
---

# ncl_mpipan(3) - Linux man page

## Name

MPIPAN - Given the area identifier of one of the areas defined by whatever database was last read by the EZMAPB routines MPLNAM, MPLNDM, MPLNDR, and MPLNRI and a name, this function has a non-zero value if and only if the area with the specified area identifier is part of some area with the specified name.

## Synopsis

IPRT=MPIPAN(IAIN,ANME)

## C-binding Synopsis

#include <ncarg/ncargC.h>

int c_mpipan (int iain, char *anme)

## Description

IAIN

is an input expression of type INTEGER, specifying the area identifier of a particular area of interest.

ANME

is an input expression of type CHARACTER, specifying a name of interest.

## C-binding Description

The C-binding argument description is the same as the FORTRAN argument description.

## Usage

The statement "IPRT=MPIPAN(IAIN,ANME)" sets IPRT non-zero if and only if the area having area identifier IAIN is a part of some area having the name ANME. For example, if IMAD is the area identifier of the little island in Lake Superior called "Lake Madeline", then MPIPAN(IMAD,'Conterminous US') has a non-zero value, but MPIPAN(IMAD,'Russia') does not.

## Examples

None.

## Access

To use MPIPAN or c_mpipan, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## See Also

Online: ezmap, ezmap_params, mapaci, mapbla, mapblm, mapdrw, mapeod, mapfst, mapgci, mapgrd, mapgrm, mapgtc, mapgti, mapgtl, mapgtr, mapint, mapiq, mapiqa, mapiqd, mapiqm, mapit, mapita, mapitd, mapitm, maplbl, maplmb, maplot, mappos, maproj, maprs, maprst, mapsav, mapset, mapstc, mapsti, mapstl, mapstr, maptra, maptri, maptrn, mapusr, mapvec, mpchln, mpfnme, mpgetc, mpgeti, mpgetl, mpgetr, mpglty, mpiaty, mpifnb, mpilnb, mpiola, mpiosa, mpipai, mpipar, mpisci, mplnam, mplndm, mplndr, mplnri, mpname, mprset, mpsetc, mpseti, mpsetl, mpsetr, supmap, supcon, ncarg_cbind

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
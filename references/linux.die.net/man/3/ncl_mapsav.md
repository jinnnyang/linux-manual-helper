---
title: ncl_mapsav(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_mapsav"
---

# ncl_mapsav(3) - Linux man page

## Name

MAPSAV - Saves the current state of EZMAP for later restoration by MAPRST.

## Synopsis

CALL MAPSAV (INFO)

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_mapsav (int info)

## Description

INFO

(an input expression, of type INTEGER) is the number of a unit to which a single unformatted record is to be written. It is the user's responsibility to position this unit. MAPSAV does not rewind it, either before or after writing the record.

## C-binding Description

The C-binding argument description is the same as the FORTRAN argument description.

## Usage

This routine allows you to save internal parameter values to a file. For a complete list of parameters available in this utility, see the ezmap_params man page.

## Examples

No example is available for MAPSAV.

## Access

To use MAPSAV or c_mapsav, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## Messages

See the ezmap man page for a description of all EZMAP error messages and/or informational messages.

## See Also

Online: ezmap, ezmap_params, mapaci, mapbla, mapblm, mapdrw, mapeod, mapfst, mapgci, mapgrd, mapgrm, mapgtc, mapgti, mapgtl, mapgtr, mapint, mapiq, mapiqa, mapiqd, mapiqm, mapit, mapita, mapitd, mapitm, maplbl, maplmb, maplot, mappos, maproj, maprs, maprst, mapset, mapstc, mapsti, mapstl, mapstr, maptra, maptri, maptrn, mapusr, mapvec, mpchln, mpfnme, mpgetc, mpgeti, mpgetl, mpgetr, mpglty, mpiaty, mpifnb, mpilnb, mpiola, mpiosa, mpipai, mpipan, mpipar, mpisci, mplnam, mplndm, mplndr, mplnri, mpname, mprset, mpsetc, mpseti, mpsetl, mpsetr, supmap, supcon, ncarg_cbind

Hardcopy: NCAR Graphics Contouring and Mapping Tutorial

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
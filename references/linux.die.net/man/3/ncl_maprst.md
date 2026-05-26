---
title: ncl_maprst(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_maprst"
---

# ncl_maprst(3) - Linux man page

## Name

MAPRST - Restores the state of EZMAP saved by an earlier call to MAPSAV.

## Synopsis

CALL MAPRST (INFO)

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_maprst (int info)

## Description

INFO

(an input expression, of type INTEGER) is the number of a unit from which a single unformatted record is to be read. It is the user's responsibility to position this unit. MAPRST does not rewind it, either before or after reading the record.

## C-binding Description

The C-binding argument description is the same as the FORTRAN argument description.

## Usage

This routine allows you to restore internal parameter values from a file. For a complete list of parameters available in this utility, see the ezmap_params man page.

## Examples

No example is available for MAPRST.

## Access

To use MAPRST or c_maprst, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## Messages

See the ezmap man page for a description of all EZMAP error messages and/or informational messages.

## See Also

Online: ezmap, ezmap_params, mapaci, mapbla, mapblm, mapdrw, mapeod, mapfst, mapgci, mapgrd, mapgrm, mapgtc, mapgti, mapgtl, mapgtr, mapint, mapiq, mapiqa, mapiqd, mapiqm, mapit, mapita, mapitd, mapitm, maplbl, maplmb, maplot, mappos, maproj, maprs, mapsav, mapset, mapstc, mapsti, mapstl, mapstr, maptra, maptri, maptrn, mapusr, mapvec, mpchln, mpfnme, mpgetc, mpgeti, mpgetl, mpgetr, mpglty, mpiaty, mpifnb, mpilnb, mpiola, mpiosa, mpipai, mpipan, mpipar, mpisci, mplnam, mplndm, mplndr, mplnri, mpname, mprset, mpsetc, mpseti, mpsetl, mpsetr, supmap, supcon, ncarg_cbind

Hardcopy: NCAR Graphics Contouring and Mapping Tutorial

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
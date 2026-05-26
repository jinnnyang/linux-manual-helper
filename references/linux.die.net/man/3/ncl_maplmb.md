---
title: "ncl_maplmb(3): Draws limb line - Linux man page"
source: "https://linux.die.net/man/3/ncl_maplmb"
---

# ncl_maplmb(3) - Linux man page

## Name

MAPLMB - Draws a limb line.

## Synopsis

CALL MAPLMB

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_maplmb()

## Description

In many filled or masked maps, you may need a limb line. You can draw a limb line by calling MAPLMB.

## Examples

Use the ncargex command to see the following relevant example: mpex07.

## Access

To use MAPLMB or c_maplmb, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## See Also

Online: ezmap, ezmap_params, mapaci, mapbla, mapblm, mapdrw, mapeod, mapfst, mapgci, mapgrd, mapgrm, mapgtc, mapgti, mapgtl, mapgtr, mapint, mapiq, mapiqa, mapiqd, mapiqm, mapit, mapita, mapitd, mapitm, maplbl, maplot, mappos, maproj, maprs, maprst, mapsav, mapset, mapstc, mapsti, mapstl, mapstr, maptra, maptri, maptrn, mapusr, mapvec, mpchln, mpfnme, mpgetc, mpgeti, mpgetl, mpgetr, mpglty, mpiaty, mpifnb, mpilnb, mpiola, mpiosa, mpipai, mpipan, mpipar, mpisci, mplnam, mplndm, mplndr, mplnri, mpname, mprset, mpsetc, mpseti, mpsetl, mpsetr, supmap, supcon, ncarg_cbind

Hardcopy: NCAR Graphics Contouring and Mapping Tutorial;

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
---
title: ncl_mapiq(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_mapiq"
---

# ncl_mapiq(3) - Linux man page

## Name

MAPIQ - Terminates a string of calls to MAPIT.

## Synopsis

CALL MAPIQ

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_mapiq()

## Description

MAPIQ has no arguments.

## Usage

MAPIQ flushes MAPIT's buffers. It is particularly important that this be done before a STOP or a CALL FRAME, and before changing the color index, dash pattern, etc.

For more information, see the man page for MAPIT.

## Examples

Use the ncargex command to see the following relevant examples: cmpgci, cmptra, mpexfi.

## Access

To use MAPIQ or c_mapiq, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## See Also

Online: ezmap, ezmap_params, mapaci, mapbla, mapblm, mapdrw, mapeod, mapfst, mapgci, mapgrd, mapgrm, mapgtc, mapgti, mapgtl, mapgtr, mapint, mapiqa, mapiqd, mapiqm, mapit, mapita, mapitd, mapitm, maplbl, maplmb, maplot, mappos, maproj, maprs, maprst, mapsav, mapset, mapstc, mapsti, mapstl, mapstr, maptra, maptri, maptrn, mapusr, mapvec, mpchln, mpfnme, mpgetc, mpgeti, mpgetl, mpgetr, mpglty, mpiaty, mpifnb, mpilnb, mpiola, mpiosa, mpipai, mpipan, mpipar, mpisci, mplnam, mplndm, mplndr, mplnri, mpname, mprset, mpsetc, mpseti, mpsetl, mpsetr, supmap, supcon, ncarg_cbind

Hardcopy: NCAR Graphics Contouring and Mapping Tutorial

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
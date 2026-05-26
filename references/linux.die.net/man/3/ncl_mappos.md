---
title: "ncl_mappos(3): Positions map on plotter frame - Linux man page"
source: "https://linux.die.net/man/3/ncl_mappos"
---

# ncl_mappos(3) - Linux man page

## Name

MAPPOS - Positions the map on the plotter frame.

## Synopsis

CALL MAPPOS (XLOW,XROW,YBOW,YTOW)

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_mappos (float xlow, float xrow, float ybow,  
float ytow)

## Description

XLOW

(an input expression, of type REAL) specifies the position of the left edge of the window. The default is .05.

XROW

(an input expression, of type REAL) specifies the position of the right edge of the window. The default is .95.

YBOW

(an input expression, of type REAL) specifies the position of the bottom edge of the window. The default is .05.

YTOW

(an input expression, of type REAL) specifies the position of the top edge of the window. The default is .95.

## C-binding Description

The C-binding argument descriptions are the same as the FORTRAN argument descriptions.

## Usage

This routine allows you to set the current values of the four EZMAP parameters 'XL', 'XR', 'YB', and 'YT'. For a complete list of parameters available in this utility, see the ezmap_params man page.

## Examples

Use the ncargex command to see the following relevant examples: caredg, ccpcica, ccpmovi, ccppole, ccpvp, cmppos, cmptit, cpex03, cpex08, mpex04, mpex05, mpex06, mpex07, epltch, fgkgpl, fpchiqu.

## Access

To use MAPPOS or c_mappos, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## Messages

See the ezmap man page for a description of all EZMAP error messages and/or informational messages.

## See Also

Online: ezmap, ezmap_params, mapaci, mapbla, mapblm, mapdrw, mapeod, mapfst, mapgci, mapgrd, mapgrm, mapgtc, mapgti, mapgtl, mapgtr, mapint, mapiq, mapiqa, mapiqd, mapiqm, mapit, mapita, mapitd, mapitm, maplbl, maplmb, maplot, maproj, maprs, maprst, mapsav, mapset, mapstc, mapsti, mapstl, mapstr, maptra, maptri, maptrn, mapusr, mapvec, mpchln, mpfnme, mpgetc, mpgeti, mpgetl, mpgetr, mpglty, mpiaty, mpifnb, mpilnb, mpiola, mpiosa, mpipai, mpipan, mpipar, mpisci, mplnam, mplndm, mplndr, mplnri, mpname, mprset, mpsetc, mpseti, mpsetl, mpsetr, supmap, supcon, ncarg_cbind

Hardcopy: NCAR Graphics Contouring and Mapping Tutorial

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
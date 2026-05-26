---
title: ncl_mpsetl(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_mpsetl"
---

# ncl_mpsetl(3) - Linux man page

## Name

MAPSTL - Sets the values of certain EZMAP parameters of type LOGICAL.

MPSETL is an alternate name for the routine MAPSTL.

## Synopsis

CALL MAPSTL (PNAM,LVAL)

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_mapstl (char *pnam, int lval)

## Description

PNAM

(an input expression, of type CHARACTER*2) specifies the name of an internal parameter whose value is to be set. Only the first two characters of this string are examined.

LVAL

(an input expression of type LOGICAL) contains the value to be given to the parameter specified by PNAM.

## C-binding Description

The C-binding argument descriptions are the same as the FORTRAN argument descriptions.

## Usage

This routine allows you to set the value of EZMAP parameters. For a complete list of parameters available in this utility, see the ezmap_params man page.

## Examples

The capabilities offered by the MAPSTL or MPSETL routines are also offered by the MAPSTI or MPSETI routines. See the examples listed on the MAPSTI or MPSETI man page.

## Access

To use MAPSTL, MPSETL, or c_mapstl, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## Messages

See the ezmap man page for a description of all EZMAP error messages and/or informational messages.

## See Also

Online: ezmap, ezmap_params, mapaci, mapbla, mapblm, mapdrw, mapeod, mapfst, mapgci, mapgrd, mapgrm, mapgtc, mapgti, mapgtl, mapgtr, mapint, mapiq, mapiqa, mapiqd, mapiqm, mapit, mapita, mapitd, mapitm, maplbl, maplmb, maplot, mappos, maproj, maprs, maprst, mapsav, mapset, mapstc, mapsti, mapstr, maptra, maptri, maptrn, mapusr, mapvec, mpchln, mpfnme, mpgetc, mpgeti, mpgetl, mpgetr, mpglty, mpiaty, mpifnb, mpilnb, mpiola, mpiosa, mpipai, mpipan, mpipar, mpisci, mplnam, mplndm, mplndr, mplnri, mpname, mprset, mpsetc, mpseti, mpsetl, mpsetr, supmap, supcon, ncarg_cbind

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
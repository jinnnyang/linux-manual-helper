---
title: ncl_mapstr(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/ncl_mapstr"
---

# ncl_mapstr(3) - Linux man page

## Name

MAPSTR - Sets the values of certain EZMAP parameters of type REAL.

MPSETR is an alternate name for the routine MAPSTR.

## Synopsis

CALL MAPSTR (PNAM,RVAL)

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_mapstr (char *pnam, float rval)

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEE7RVU5alGKlNMGQEv4wFG0&pixel=true) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/temu-avi/image-crop/e48a8d17-7b4f-4ab4-bd33-1eb91bd1576d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/temu-avi/image-crop/e48a8d17-7b4f-4ab4-bd33-1eb91bd1576d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSO9vlInQw3mg6wRAhbiA9Yv3lT14GsFg0MoMaB0lkWi1UzfJ-jEqEN0TQ-eIckX9Ef7utrLarVuXb_Kev3G5X-HmRP0g)

PNAM

(an input expression, of type CHARACTER*2) specifies the name of an internal parameter whose value is to be set. Only the first two characters of this string are examined.

RVAL

(an input expression of type REAL) contains the value to be given to the parameter specified by PNAM.

## C-binding Description

The C-binding argument descriptions are the same as the FORTRAN argument descriptions.

## Usage

This routine allows you to set the current value of EZMAP parameters. For a complete list of parameters available in this utility, see the ezmap_params man page.

## Examples

Use the ncargex command to see the following relevant examples: cezmap1, cezmap2, cezmap3, cmpclr, cmpdd, cmpdrw, cmpel, cmpfil, cmpgrd, cmpgrp, cmpitm, cmplab, cmplbl, cmplot, cmpmsk, cmpsat, cmptit, cmptra, cmpusr, cpex01, cpex09, mpex05, mpex06, mpex10, mpexfi, epltch, tezmap, fgkgpl, fgkgtx, fngngdts, fpchiqu.

## Access

To use MAPSTR, MPSETR, or c_mapstr load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## Messages

See the ezmap man page for a description of all EZMAP error messages and/or informational messages.

## See Also

Online: ezmap, ezmap_params, mapaci, mapbla, mapblm, mapdrw, mapeod, mapfst, mapgci, mapgrd, mapgrm, mapgtc, mapgti, mapgtl, mapgtr, mapint, mapiq, mapiqa, mapiqd, mapiqm, mapit, mapita, mapitd, mapitm, maplbl, maplmb, maplot, mappos, maproj, maprs, maprst, mapsav, mapset, mapstc, mapsti, mapstl, maptra, maptri, maptrn, mapusr, mapvec, mpchln, mpfnme, mpgetc, mpgeti, mpgetl, mpgetr, mpglty, mpiaty, mpifnb, mpilnb, mpiola, mpiosa, mpipai, mpipan, mpipar, mpisci, mplnam, mplndm, mplndr, mplnri, mpname, mprset, mpsetc, mpseti, mpsetl, mpsetr, supmap, supcon, ncarg_cbind

Hardcopy: NCAR Graphics Contouring and Mapping Tutorial

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
---
title: "ncl_gschh(3): sets char height for text - Linux man page"
source: "https://linux.die.net/man/3/ncl_gschh"
---

# ncl_gschh(3) - Linux man page

## Name

GSCHH (Set character height) - sets the character height for text.

## Synopsis

CALL GSCHH (CHH)

## C-binding Synopsis

#include <ncarg/gks.h>

void gset_char_ht(Gdouble char_ht);

## Description

CHH
: (Real, Input) - Gives the height in world coordinates at which a character is drawn using the GTX output primitive. CHH > 0. By default CHH = 0.01.

## Access

To use GKS routines, load the NCAR GKS-0A library ncarg_gks.

## See Also

Online: gtx, gstxp, gstxal, gstxfp, gschsp, gschup, gschxp, gscr, gstxci, gqtxp, gqtxal, gqtxfp, gqchh, gqchsp, gqchup, gqchxp, plotchar, gset_char_ht

Hardcopy: User's Guide for NCAR GKS-0A Graphics; NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
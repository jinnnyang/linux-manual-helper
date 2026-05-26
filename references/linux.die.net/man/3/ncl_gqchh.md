---
title: "ncl_gqchh(3): retrieves current char height - Linux man page"
source: "https://linux.die.net/man/3/ncl_gqchh"
---

# ncl_gqchh(3) - Linux man page

## Name

GQCHH (Inquire character height) - retrieves the current character height.

## Synopsis

CALL GQCHH (ERRIND, CHH)

## C-binding Synopsis

#include <ncarg/gks.h>

void ginq_char_ht(Gint *err_ind, Gdouble *char_ht);

## Description

ERRIND
: (Integer, Output) - If the inquired value cannot be returned correctly, a non-zero error indicator is returned in ERRIND, otherwise a zero is returned. Consult "User's Guide for NCAR GKS-0A Graphics" for a description of the meaning of the error indicators.

CHH
: (Real, Output) - Contains the current character height as set by default or by GSCHH.

## Access

To use GKS routines, load the NCAR GKS-0A library ncarg_gks.

## See Also

Online: gtx, gstxp, gstxal, gstxfp, gschh, gschsp, gschup, gschxp, gscr, gstxci, gqtxp, gqtxal, gqtxfp, gqchsp, gqchup, gqchxp, plotchar, ginq_char_ht

Hardcopy: User's Guide for NCAR GKS-0A Graphics; NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
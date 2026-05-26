---
title: ncl_gqtxci(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_gqtxci"
---

# ncl_gqtxci(3) - Linux man page

## Name

GQTXCI (Inquire text color index) - retrieves the current text color index.

## Synopsis

CALL GQTXCI (ERRIND, COLI)

## C-binding Synopsis

#include <ncarg/gks.h>

void ginq_text_colr_ind(Gint *err_ind, Gint *text_colr_ind);

## Description

ERRIND
: (Integer, Output) - If the inquired value cannot be returned correctly, a non-zero error indicator is returned in ERRIND, otherwise a zero is returned. Consult "User's Guide for NCAR GKS-0A Graphics" for a description of the meaning of the error indicators.

COLI
: (Integer, Output) - Returns the current text color index as set by default or by a call to GSTXCI.

## Access

To use GKS routines, load the NCAR GKS-0A library ncarg_gks.

## See Also

Online: gtx, gstxp, gstxal, gstxfp, gschh, gschsp, gschup, gschxp, gscr, gstxci, gqtxp, gqtxal, gqtxfp, gqchh, gqchsp, gqchup, gqchxp, plotchar, ginq_text_colr_ind

Hardcopy: User's Guide for NCAR GKS-0A Graphics; NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
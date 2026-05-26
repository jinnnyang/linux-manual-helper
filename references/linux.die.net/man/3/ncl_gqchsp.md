---
title: ncl_gqchsp(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_gqchsp"
---

# ncl_gqchsp(3) - Linux man page

## Name

GQCHSP (Inquire character spacing) - retrieves the current value for character spacing.

## Synopsis

CALL GQCHSP (ERRIND, CHSP)

## C-binding Synopsis

#include <ncarg/gks.h>

void ginq_char_space(Gint *err_ind, Gdouble *char_space);

## Description

ERRIND
: (Integer, Output) - If the inquired value cannot be returned correctly, a non-zero error indicator is returned in ERRIND, otherwise a zero is returned. Consult "User's Guide for NCAR GKS-0A Graphics" for a description of the meaning of the error indicators.

CHSP
: (Real, Output) - Contains the current value for character spacing as set by default or by a call to GSCHSP.

## Access

To use GKS routines, load the NCAR GKS-0A library ncarg_gks.

## See Also

Online: gtx, gstxp, gstxal, gstxfp, gschh, gschsp, gschup, gschxp, gscr, gstxci, gqtxp, gqtxal, gqtxfp, gqchh, gqchup, gqchxp, plotchar, ginq_char_space

Hardcopy: User's Guide for NCAR GKS-0A Graphics; NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
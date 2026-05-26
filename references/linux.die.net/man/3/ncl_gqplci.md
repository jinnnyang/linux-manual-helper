---
title: "ncl_gqplci(3): gets polyline color index - Linux man page"
source: "https://linux.die.net/man/3/ncl_gqplci"
---

# ncl_gqplci(3) - Linux man page

## Name

GQPLCI (Inquire polyline color index) - gets the polyline color index.

## Synopsis

CALL GQPLCI (ERRIND, COLI)

## C-binding Synopsis

#include <ncarg/gks.h>

void ginq_line_colr_ind(Gint *err_ind, Gint *line_colr_ind);

## Description

ERRIND
: (Integer, Output) - If the inquired value cannot be returned correctly, a non-zero error indicator is returned in ERRIND, otherwise a zero is returned. Consult "User's Guide for NCAR GKS-0A Graphics" for a description of the meaning of the error indicators.

COLI
: (Integer, Output) - Returns the polyline color index as set by default of by a call to GSPLCI.

## Access

To use GKS routines, load the NCAR GKS-0A library ncarg_gks.

## See Also

Online: gpl, gsln, gslwsc, gscr, gsplci, gqln, gqlwsc, gqplci, ginq_line_colr_ind, dashline

Hardcopy: User's Guide for NCAR GKS-0A Graphics; NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
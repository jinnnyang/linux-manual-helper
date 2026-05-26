---
title: ncl_gqfaci(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_gqfaci"
---

# ncl_gqfaci(3) - Linux man page

## Name

GQFACI (Inquire fill area color index) - retrieves the current fill area color index.

## Synopsis

CALL GQFACI (ERRIND, COLI)

## C-binding Synopsis

#include <ncarg/gks.h>

void ginq_fill_colr_ind(Gint *err_ind, Gint *fill_colr_ind);

## Description

ERRIND
: (Integer, Output) - If the inquired value cannot be returned correctly, a non-zero error indicator is returned in ERRIND, otherwise a zero is returned. Consult "User's Guide for NCAR GKS-0A Graphics" for a description of the meaning of the error indicators.

COLI
: (Integer, Output) - Returns the current fill area color index as set by default or by a call to GSFACI.

## Access

To use GKS routines, load the NCAR GKS-0A library ncarg_gks.

## See Also

Online: gfa, gsfais, gsfasi, gscr, gsfaci, gqfais, gqfasi, areas, ginq_fill_colr_ind

Hardcopy: "User's Guide for NCAR GKS-0A Graphics"

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
---
title: ncl_gqfais(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_gqfais"
---

# ncl_gqfais(3) - Linux man page

## Name

GQFAIS (Inquire fill area interior style) - retrieves the current value for fill area interior style.

## Synopsis

CALL GQFAIS (ERRIND, INTS)

## C-binding Synopsis

#include <ncarg/gks.h>

void ginq_fill_int_style(Gint *err_ind, Gfill_int_style *fill_int_style);

## Description

ERRIND
: (Integer, Output) - If the inquired value cannot be returned correctly, a non-zero error indicator is returned in ERRIND, otherwise a zero is returned. Consult "User's Guide for NCAR GKS-0A Graphics" for a description of the meaning of the error indicators.

INTS
: (Integer, Output) - Returns the current value for fill style as set by default or by a call to GSFAIS.

## Access

To use GKS routines, load the NCAR GKS-0A library ncarg_gks.

## See Also

Online: gfa, gsfais, gsfasi, gscr, gsfaci, gqfasi, areas, ginq_fill_int_style

Hardcopy: "User's Guide for NCAR GKS-0A Graphics";

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
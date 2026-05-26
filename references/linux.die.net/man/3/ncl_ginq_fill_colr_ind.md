---
title: ncl_ginq_fill_colr_ind(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_ginq_fill_colr_ind"
---

# ncl_ginq_fill_colr_ind(3) - Linux man page

## Name

ginq_fill_colr_ind (Inquire fill area color index) - retrieves the current fill area color index.

## Synopsis

#include <ncarg/gks.h>

void ginq_fill_colr_ind(Gint *err_ind, Gint *fill_colr_ind);

## Description

err_ind
: (Output) - If the inquired value cannot be returned correctly, a non-zero error indicator is returned in err_ind, otherwise a zero is returned. Consult "User's Guide for NCAR GKS-0A Graphics" for a description of the meaning of the error indicators.

fill_colr_ind
: (Output) - Returns the current fill area color index as set by default or by a call to gset_fill_colr_ind.

## Access

To use the GKS C-binding routines, load the ncarg_gks and ncarg_c libraries.

## See Also

Online: *****gfill_area** (3NCARG)*** **,** *****gset_fill_int_style** (3NCARG)*** **,** *****gset_fill_style_ind** (3NCARG)*** **,** *****gset_colr_rep** (3NCARG)*** **,** *****gset_fill_colr_ind** (3NCARG)*** **,** *****ginq_fill_int_style** (3NCARG)*** **,** *****ginq_fill_style_ind** (3NCARG)*** **,** *****areas** (3NCARG)*** **,** *****gks** (3NCARG)*** **,** *****ncarg_gks_cbind** (3NCARG)***

Hardcopy: User's Guide for NCAR GKS-0A Graphics; NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
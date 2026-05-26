---
title: ncl_gset_linetype(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_gset_linetype"
---

# ncl_gset_linetype(3) - Linux man page

## Name

gset_linetype (Set line type) - sets the line type to solid or various dashed patterns.

## Synopsis

#include <ncarg/gks.h>

void gset_linetype(Gint linetype);

## Description

linetype
: (Input) - The type of polyline to be drawn. Options are:

< 0
: Implementation dependent (not used in NCAR GKS-0A)

1
: Solid line (default)

2
: Dashed line

3
: Dotted line

4
: Dashed dotted line

>= 5
: Reserved for registration or future standardization (not used in NCAR GKS-0A)

## Access

To use the GKS C-binding routines, load the ncarg_gks and ncarg_c libraries.

## See Also

Online: *****gpolyline** (3NCARG)*** **,** *****gset_linewidth** (3NCARG)*** **,** *****gset_colr_rep** (3NCARG)*** **,** *****gset_line_colr_ind** (3NCARG)*** **,** *****ginq_linetype** (3NCARG)*** **,** *****ginq_linewidth** (3NCARG)*** **,** *****ginq_line_colr_ind** (3NCARG)*** **,** *****dashline** (3NCARG)*** **,** *****gks** (3NCARG)*** **,** *****ncarg_gks_cbind** (3NCARG)***

Hardcopy: User's Guide for NCAR GKS-0A Graphics; NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
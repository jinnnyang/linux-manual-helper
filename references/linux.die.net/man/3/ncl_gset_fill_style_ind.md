---
title: ncl_gset_fill_style_ind(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_gset_fill_style_ind"
---

# ncl_gset_fill_style_ind(3) - Linux man page

## Name

gset_fill_style_ind (Set fill are style index) - sets the fill area style index.

## Synopsis

#include <ncarg/gks.h>

void gset_fill_style_ind(Gint fill_style_ind);

## Description

fill_style_ind
: (Input) - Specifies workstation-dependent options for hatch or pattern fills. Pattern fill options are not supported in NCAR Graphics. Hatch fill options are:

1
: Horizontal lines (default)

2
: Vertical lines

3
: Lines of positive slope

4
: Lines of negative slope

5
: Horizontal and vertical lines

6
: Lines of positive and negative slope

## Access

To use the GKS C-binding routines, load the ncarg_gks and ncarg_c libraries.

## See Also

Online: *****gfill_area** (3NCARG)*** **,** *****gset_fill_int_style** (3NCARG)*** **,** *****gset_colr_rep** (3NCARG)*** **,** *****gset_fill_colr_ind** (3NCARG)*** **,** *****ginq_fill_int_style** (3NCARG)*** **,** *****ginq_fill_style_ind** (3NCARG)*** **,** *****areas** (3NCARG)*** **,** *****gks** (3NCARG)*** **,** *****ncarg_gks_cbind** (3NCARG)***

Hardcopy: User's Guide for NCAR GKS-0A Graphics; NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.
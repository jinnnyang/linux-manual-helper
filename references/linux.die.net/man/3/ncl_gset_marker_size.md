---
title: ncl_gset_marker_size(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_gset_marker_size"
---

# ncl_gset_marker_size(3) - Linux man page

## Name

gset_marker_size (Set marker size scale factor) - sets the polymarker size scale factor -- the relative size of the marker.

## Synopsis

#include <ncarg/gks.h>

void gset_marker_size(Gdouble marker_size);

## Description

marker_size
: (Input) A scale factor to control the size of the marker. It must be greater than or equal to 0. Since marker_size = 1.0 by default, setting marker_size = 2.0 doubles polymarker size.

## Access

To use the GKS C-binding routines, load the ncarg_gks and ncarg_c libraries.

## See Also

Online: *****gpolymarker** (3NCARG)*** **,** *****gset_marker_type** (3NCARG)*** **,** *****gset_colr_rep** (3NCARG)*** **,** *****gset_marker_colr_ind** (3NCARG)*** **,** *****ginq_marker_type** (3NCARG)*** **,** *****ginq_marker_size** (3NCARG)*** **,** *****ginq_marker_colr_ind** (3NCARG)*** **,** *****point** (3NCARG)*** **,** *****points** (3NCARG)*** **,** *****gks** (3NCARG)*** **,** *****ncarg_gks_cbind** (3NCARG)***

Hardcopy: User's Guide for NCAR GKS-0A Graphics; NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
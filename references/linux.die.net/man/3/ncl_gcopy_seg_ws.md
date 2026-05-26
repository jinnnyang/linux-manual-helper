---
title: ncl_gcopy_seg_ws(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_gcopy_seg_ws"
---

# ncl_gcopy_seg_ws(3) - Linux man page

## Name

gcopy_seg_ws (Copy segment to workstation) - copies a GKS segment to a GKS workstation.

## Synopsis

#include <ncarg/gks.h>

void gcopy_seg_ws(Gint ws_id, Gint seg_name);

## Description

ws_id
: (Input) - Specifies the workstation identifier (as defined in a gopen_ws call) that is to receive the segment copy.

seg_name
: (Input) - Identifies the segment that is to be copied to the specified workstation. seg_name must have been used in a previous call to gcreate_seg.

## Access

To use the GKS C-binding routines, load the ncarg_gks and ncarg_c libraries.

## See Also

Online: *****geval_tran_matrix** (3NCARG)*** **,** *****gaccum_tran_matrix** (3NCARG)*** **,** *****gclose_seg** (3NCARG)*** **,** *****gcreate_seg** (3NCARG)*** **,** *****gdel_seg** (3NCARG)*** **,** *****ginq_name_open_seg** (3NCARG)*** **,** *****ginq_set_seg_names** (3NCARG)*** **,** *****gset_seg_tran** (3NCARG)*** **,** *****gks** (3NCARG)*** **,** *****ncarg_gks_cbind** (3NCARG)***

Hardcopy: User's Guide for NCAR GKS-0A Graphics; NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
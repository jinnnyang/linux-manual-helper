---
title: "ncl_gdel_seg(3): deletes GKS segment - Linux man page"
source: "https://linux.die.net/man/3/ncl_gdel_seg"
---

# ncl_gdel_seg(3) - Linux man page

## Name

gdel_seg (Delete segment) - deletes a GKS segment.

## Synopsis

#include <ncarg/gks.h>

void gdel_seg(Gint seg_name);

## Description

seg_name
: (Input) - Specifies the segment identifier for a segment that will be deleted by a call to this function.

## Usage

The segment name is removed from the set of names of segments that are currently in use.

## Access

To use the GKS C-binding routines, load the ncarg_gks and ncarg_c libraries.

## See Also

Online: *****geval_tran_matrix** (3NCARG)*** **,** *****gaccum_tran_matrix** (3NCARG)*** **,** *****gclose_seg** (3NCARG)*** **,** *****gcreate_seg** (3NCARG)*** **,** *****gcopy_seg_ws** (3NCARG)*** **,** *****ginq_name_open_seg** (3NCARG)*** **,** *****ginq_set_seg_names** (3NCARG)*** **,** *****gset_seg_tran** (3NCARG)*** **,** *****gks** (3NCARG)*** **,** *****ncarg_gks_cbind** (3NCARG)***

Hardcopy: User's Guide for NCAR GKS-0A Graphics; NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
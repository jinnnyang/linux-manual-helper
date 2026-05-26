---
title: ncl_gset_marker_type(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_gset_marker_type"
---

# ncl_gset_marker_type(3) - Linux man page

## Name

gset_marker_type (Set marker type) - sets the type of polymarker to be used in subsequent GPM calls.

## Synopsis

#include <ncarg/gks.h>

void gset_marker_type(Gint marker_type);

## Description

marker_type
: (Input) - Selects the type of marker to be drawn. Options are:

< 0
: implementation dependent (not used in NCAR GKS-0A)

1
: . (dot)

2
: + (plus)

3
: * (asterisk) This is the default

4
: o (circle)

5
: X (cross)

>= 6
: reserved for registration or future standardization

## Access

To use the GKS C-binding routines, load the ncarg_gks and ncarg_c libraries.

## See Also

Online: *****gpolymarker** (3NCARG)*** **,** *****gset_marker_size** (3NCARG)*** **,** *****gset_colr_rep** (3NCARG)*** **,** *****gset_marker_colr_ind** (3NCARG)*** **,** *****ginq_marker_type** (3NCARG)*** **,** *****ginq_marker_size** (3NCARG)*** **,** *****ginq_marker_colr_ind** (3NCARG)*** **,** *****point** (3NCARG)*** **,** *****points** (3NCARG)*** **,** *****ngdots** (3NCARG)*** **,** *****gks** (3NCARG)*** **,** *****ncarg_gks_cbind** (3NCARG)***

Hardcopy: User's Guide for NCAR GKS-0A Graphics; NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.
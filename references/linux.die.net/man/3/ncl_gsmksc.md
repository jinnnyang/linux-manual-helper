---
title: ncl_gsmksc(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_gsmksc"
---

# ncl_gsmksc(3) - Linux man page

## Name

GSMKSC (Set marker size scale factor) - sets the polymarker size scale factor -- the relative size of the marker.

## Synopsis

CALL GSMKSC (MSZSF)

## C-binding Synopsis

#include <ncarg/gks.h>

void gset_marker_size(Gdouble marker_size);

## Description

MSZSF
: (Real, Input) - A scale factor to control the size of the marker. It must be greater than or equal to 0. Since MSZSF = 1.0 by default, setting MSZSF = 2.0 doubles polymarker size.

## Access

To use GKS routines, load the NCAR GKS-0A library ncarg_gks.

## See Also

Online: gpm, gsmk, gscr, gspmci, gqmk, gqmksc, gqpmci, point, points, gset_marker_size

Hardcopy: User's Guide for NCAR GKS-0A Graphics; NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.